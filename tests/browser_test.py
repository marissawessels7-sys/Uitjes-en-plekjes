"""Browserregressies. Alleen synthetische data; nooit eigen browserprofiel of echte OAuth."""
import base64
import csv
import io
import json
import os
import re
import sys
import unittest
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from playwright.sync_api import sync_playwright, expect

ROOT = Path(__file__).resolve().parents[1]
HTML = ROOT / "index.html"
OUT = ROOT / "test-results"
OUT.mkdir(exist_ok=True)
LIVE = "https://marissawessels7-sys.github.io/Uitjes-en-plekjes/"
LOCAL = "http://localhost:8765/"
KEY = "uitjes-en-plekjes-v1"
LEAFLET = Path(os.environ["LEAFLET_DIST"])
# Eén transparante PNG als kaarttegel. Echte Leaflet, geen echte kaart- of routeverzoeken.
TILE = base64.b64decode("iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8/x8AAwMCAO+jN2kAAAAASUVORK5CYII=")
FOOD_HEADERS = ["Category", "Name", "Soort", "Adress", "Locatie", "Latitude",
                "Longitude", "Lunchgerechten", "Hoofdgerechten", "Liked", "Geweest", "Reistijd", "Vertrekpunt"]
WALK_HEADERS = ["Categorie", "Locatie", "Startpunt", "km", "Looptijd", "route naam",
                "Geweest", "Nogmaals heen", "Latitude", "Longitude"]
FOOD = [
    ["Lunch", "TEST Lunch", "Cafe", "TEST Straat 1, 1234 ZZ", "Testplaats", "52.01", "5.01", "TEST Tosti", "", "TEST oorspronkelijke beoordeling", "Ja", "999", "TEST_PRIVACY"],
    ["Lunch", "TEST Lunch", "Snackbar", "TEST Straat 1, 1234 ZZ", "Testplaats", "52.01", "5.01", "TEST Kroket", "", "", "", "", ""],
    ["Diner", "TEST Diner", "", "TEST Straat 2, 1234 ZZ", "Testplaats", "52.02", "5.02", "", "TEST Pizza", "", "", "", ""],
    ["Lunch en diner", "TEST Beide", "", "TEST Straat 3, 1234 ZZ", "Testplaats", "52.03", "5.03", "TEST Brood", "TEST Kip", "", "", "", ""],
    ["", "TEST Overig", "Cafetaria", "TEST Straat 4, 1234 ZZ", "Testplaats", "52.04", "5.04", "", "", "", "", "", ""],
]
WALK = [
    ["Wandelnetwerk", "Testbos", "TEST Start A", "2", "24", "Groen", "", "", "52.05", "5.05"],
    ["Wandelnetwerk", "Testbos", "TEST Start A", "8", "96", "Rood", "", "", "52.05", "5.05"],
    ["Wandelnetwerk", "Testbos", "TEST Start B", "2", "24", "Groen", "", "", "52.06", "5.06"],
]

def file_csv(name, headers, rows):
    f = io.StringIO(newline="")
    csv.writer(f).writerows([headers, *rows])
    return {"name": name, "mimeType": "text/csv", "buffer": f.getvalue().encode("utf-8")}

class Harness(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pw = sync_playwright().start()
        cls.browser = cls.pw.chromium.launch(headless=True)
        expect.set_options(timeout=10000)

    @classmethod
    def tearDownClass(cls):
        cls.browser.close()
        cls.pw.stop()

    def open(self, live=False, desktop=False, gps=False, sync=False):
        self.errors = []
        self.remote = None
        self.patches = 0
        self.route_batches = []
        self.context = self.browser.new_context(
            viewport={"width": 1280 if desktop else 390, "height": 900 if desktop else 844},
            is_mobile=not desktop, has_touch=not desktop,
            device_scale_factor=1, accept_downloads=True,
            locale="nl-NL", timezone_id="Europe/Amsterdam",
            geolocation={"latitude": 51.12345, "longitude": 4.12345},
            permissions=["geolocation"] if gps else [],
            service_workers="block",
        )
        self.addCleanup(self.context.close)
        if not gps:
            self.context.add_init_script("""
                Object.defineProperty(navigator, 'geolocation', {value: {
                    getCurrentPosition(ok, fail) { queueMicrotask(() => fail({code: 1})); }
                }});
            """)
        if sync:
            self.context.add_init_script("""
                globalThis.oauthPrompts = [];
                globalThis.google = {accounts:{oauth2:{
                    hasGrantedAllScopes:()=>true,
                    initTokenClient:({callback})=>({requestAccessToken:(config)=>{
                        globalThis.oauthPrompts.push(config.prompt);
                        callback({access_token:'SYNTHETIC_TOKEN', expires_in:3600});
                    }})
                }}};
            """)
        self.page = self.context.new_page()
        self.page.set_default_timeout(10000)
        self.page.on("pageerror", lambda e: self.errors.append(str(e)))
        self.addCleanup(self.check_errors)
        self.live = live
        self.context.route("**/*", self.handle_request)
        response = self.page.goto(LIVE if live else LOCAL, wait_until="load", timeout=45000)
        self.assertIsNotNone(response)
        self.assertTrue(response.ok, "App HTTP-status: " + str(response.status))
        expect(self.page.locator("h1")).to_have_text("Uitjes & Plekjes")
        expect(self.page.locator("header p")).to_contain_text(re.compile(r"v\d+\.\d+"))
        # Een nieuwe browsercontext mag nooit gebruikersdata bevatten.
        self.count("0 items", "0 plekken")
        expect(self.page.locator("#syncStatus")).to_contain_text("Niet verbonden")
        if live:
            print("LIVE HTML gelijk aan checkout:", response.body() == HTML.read_bytes(), flush=True)
            print("LIVE versie:", self.page.locator("header p").inner_text(), flush=True)
            # Op main wachten we in de workflow op de verwachte HTML; afwijking is een deployment-fout.
            if os.environ.get("REQUIRE_LIVE_MATCH") == "1":
                self.assertEqual(response.body(), HTML.read_bytes(), "Live HTML wijkt af van checkout")

    def check_errors(self):
        self.assertEqual(self.errors, [], "Onverwachte JavaScript-fouten")

    def handle_request(self, route):
        url = urlparse(route.request.url)
        if url.hostname == "localhost" and url.path == "/" and not self.live:
            return route.fulfill(status=200, content_type="text/html; charset=utf-8", body=HTML.read_text(encoding="utf-8"))
        if self.live and route.request.resource_type == "document" and url.hostname == urlparse(LIVE).hostname and url.path == urlparse(LIVE).path:
            return route.continue_()
        if url.hostname == "unpkg.com" and url.path.startswith("/leaflet@1.9.4/dist/"):
            filename = url.path.removeprefix("/leaflet@1.9.4/dist/")
            if filename in ("leaflet.js", "leaflet.css"):
                return route.fulfill(status=200, path=str(LEAFLET / filename),
                                     content_type="application/javascript" if filename.endswith(".js") else "text/css")
            if filename in ("images/layers.png", "images/layers-2x.png", "images/marker-icon.png",
                            "images/marker-icon-2x.png", "images/marker-shadow.png"):
                return route.fulfill(status=200, path=str(LEAFLET / filename), content_type="image/png")
        if url.hostname == "tile.openstreetmap.org":
            return route.fulfill(status=200, content_type="image/png", body=TILE)
        if url.hostname == "accounts.google.com":
            return route.fulfill(status=200, content_type="application/javascript", body="/* Geen echte Google-aanmelding in test */")
        if url.hostname == "routing.openstreetmap.de":
            n = len(parse_qs(url.query)["destinations"][0].split(";"))
            self.route_batches.append(n)
            durations = [600] * n
            if len(self.route_batches) == 1:
                durations[-1] = None
            return route.fulfill(json={"code": "Ok", "durations": [durations]})
        if url.hostname == "www.googleapis.com":
            self.assertEqual(route.request.headers.get("authorization"), "Bearer SYNTHETIC_TOKEN")
            return self.drive(route, url)
        # Alle overige externe verzoeken (PDOK, Maps, echte Drive, enz.) blokkeren.
        return route.abort()

    def drive(self, route, url):
        req = route.request
        query = parse_qs(url.query)
        if req.method == "POST" and url.path == "/upload/drive/v3/files":
            raw = req.post_data
            self.remote = raw.split("\r\n\r\n", 2)[2].rsplit("\r\n--", 1)[0]
            json.loads(self.remote)
            return route.fulfill(json={"id": "test-private-file", "shared": False})
        if req.method == "PATCH" and url.path == "/upload/drive/v3/files/test-private-file":
            self.patches += 1
            self.remote = req.post_data
            json.loads(self.remote)
            return route.fulfill(json={"id": "test-private-file"})
        if url.path == "/drive/v3/files":
            return route.fulfill(json={"files": []})
        if url.path == "/drive/v3/files/test-private-file":
            if query.get("alt") == ["media"]:
                return route.fulfill(status=200, content_type="application/json", body=self.remote, headers={"ETag": '"synthetic"'})
            return route.fulfill(json={"id": "test-private-file", "shared": False, "trashed": False})
        return route.fulfill(status=404, json={"error": "Onbekend gesimuleerd verzoek"})

    def count(self, items, places=None):
        expect(self.page.locator("#counter")).to_contain_text(items)
        if places:
            expect(self.page.locator("#counter")).to_contain_text(places)

    def upload(self, *files):
        self.page.locator("#file").set_input_files(list(files))
        expect(self.page.locator("#status")).to_contain_text("bestanden verwerkt")

    def fixtures(self):
        self.upload(file_csv("test-food.csv", FOOD_HEADERS, FOOD), file_csv("test-walk.csv", WALK_HEADERS, WALK))
        self.count("8 items", "6 plekken")
        expect(self.page.locator("#counter")).to_contain_text("6 op kaart")

    def storage(self):
        return self.page.evaluate("(key) => JSON.parse(localStorage.getItem(key))", KEY)

    def no_overflow(self):
        self.assertTrue(self.page.evaluate("document.documentElement.scrollWidth <= window.innerWidth + 2"),
                        "Horizontale overflow op testviewport")

    def test_mobile_map_and_filters(self):
        self.open()
        expect(self.page.locator("#originStatus")).to_contain_text("toestemming geweigerd")
        self.fixtures()
        p = self.page
        p.locator("#mapBtn").click()
        expect(p.locator("#map .pin")).to_have_count(6)
        p.locator('[data-type="food"]').click()
        self.count("5 items", "4 plekken")
        expect(p.locator("#map .pin")).to_have_count(4)
        for key, n in [("lunch", 2), ("diner", 1), ("both", 1), ("food", 1)]:
            p.locator(f'[data-food="{key}"]').click()
            self.count(f"{n} items", "1 plekken")
            expect(p.locator(f'[data-food="{key}"]')).to_have_attribute("aria-pressed", "true")
            expect(p.locator("#map .pin")).to_have_count(1)
        p.locator('[data-food="clear"]').click()
        self.count("5 items")
        p.locator("#listBtn").click()
        expect(p.locator("#list .menu-section").first).to_be_visible()
        expect(p.locator("#list").get_by_text("TEST Tosti", exact=True)).to_be_visible()
        p.locator('[data-type="walk"]').click()
        self.count("3 items", "2 plekken")
        p.locator('[data-distance="d0"]').click()
        self.count("2 items", "2 plekken")
        p.locator('[data-distance="clear"]').click()
        self.count("3 items")
        p.locator("#mapBtn").click()
        self.no_overflow()
        p.screenshot(path=str(OUT / "broncode-mobiel.png"), full_page=True)

    def test_import_export_restore_and_preferences(self):
        self.open()
        self.fixtures()
        p = self.page
        p.locator('[data-type="food"]').click()
        p.locator("#listBtn").click()
        original = next(r for r in self.storage()["items"] if r["raw"].get("Soort") == "Cafe")
        p.locator(f'#list [data-action="fav"][data-id="{original["id"]}"]').click()
        changed = FOOD[0].copy()
        changed[7] = ""
        changed[9] = "TEST overschrijven"
        changed[10] = "Nee"
        self.upload(file_csv("test-merge.csv", FOOD_HEADERS, [changed]))
        self.count("5 items", "4 plekken")
        row = next(r for r in self.storage()["items"] if r["id"] == original["id"])
        self.assertTrue(row["fav"])
        self.assertEqual(row["raw"]["Liked"], original["raw"]["Liked"])
        self.assertEqual(row["raw"]["Geweest"], "Ja")
        self.assertEqual(row["raw"]["Lunchgerechten"], "TEST Tosti")
        self.upload(file_csv("test-food.csv", FOOD_HEADERS, FOOD), file_csv("test-walk.csv", WALK_HEADERS, WALK))
        self.assertEqual(len(self.storage()["items"]), 8)
        self.assertEqual(len({r["id"] for r in self.storage()["items"]}), 8)
        p.locator("#settingsBtn").click()
        p.locator("#pinSize").select_option("44")
        p.locator("#pinStyle").select_option("icon")
        p.locator("#closeSettings").click()
        p.reload(wait_until="load")
        self.count("8 items", "6 plekken")
        self.assertEqual(self.storage()["settings"]["size"], 44)
        self.assertEqual(self.storage()["settings"]["style"], "icon")
        with p.expect_download() as dl:
            p.locator("#backup").click()
        backup = dl.value.path().read_text(encoding="utf-8")
        self.assertNotIn("TEST_PRIVACY", backup)
        self.assertNotIn('"Reistijd"', backup)
        self.assertNotIn('"Vertrekpunt"', backup)
        self.assertNotIn("51.12345", backup)
        self.assertEqual(len(json.loads(backup)["items"]), 8)
        p.locator("#exportType").select_option("food")
        with p.expect_download() as dl:
            p.locator("#export").click()
        csv_text = dl.value.path().read_text(encoding="utf-8-sig")
        exported = list(csv.DictReader(io.StringIO(csv_text)))
        self.assertEqual(len(exported), 5)
        self.assertNotIn("Reistijd", exported[0])
        self.assertNotIn("Vertrekpunt", exported[0])
        p.once("dialog", lambda dialog: dialog.accept())
        p.locator("#restore").set_input_files({"name":"test-backup.json","mimeType":"application/json","buffer":backup.encode()})
        expect(p.locator("#status")).to_have_text("Back-up hersteld")
        self.count("8 items", "6 plekken")
        self.assertEqual(self.storage()["settings"]["size"], 44)

    def test_simulated_gps_and_routes(self):
        self.open(gps=True)
        p = self.page
        expect(p.locator("#originSummary")).to_have_text("Actuele GPS-locatie")
        # 26 afzonderlijke fictieve bestemmingen: batch 25 + 1.
        rows = [["Wandelnetwerk", "Testbos", f"TEST Start {i}", "2", "24",
                 "Groen", "", "", str(52.1 + i/1000), str(5.1 + i/1000)] for i in range(26)]
        self.upload(file_csv("test-batches.csv", WALK_HEADERS, rows))
        self.count("26 items", "26 plekken")
        expect(p.locator("#originStatus")).to_contain_text("Berekening voltooid", timeout=30000)
        self.assertEqual(self.route_batches, [25, 1])
        expect(p.locator("#originStatus")).to_contain_text("25 van 26")
        expect(p.locator("#list .travel-pill").filter(has_text="Reistijd onbekend")).to_have_count(1)
        p.get_by_text("Filters", exact=True).click()
        p.locator("#drive").fill("10")
        p.locator("#unknown").uncheck()
        self.count("25 items")
        p.locator("#reset").click()
        self.count("26 items")
        link = p.locator("#list a[href*='google.com/maps/dir']").first.get_attribute("href")
        self.assertIn("travelmode=driving", link)
        self.assertRegex(parse_qs(urlparse(link).query)["destination"][0], r"^52\.\d+,5\.\d+$")
        p.locator("#originPanel summary").click()
        p.locator("#originReset").click()
        expect(p.locator("#originSummary")).to_have_text("Geen locatie")
        expect(p.locator("#list .travel-pill").filter(has_text="Reistijd onbekend")).to_have_count(26)
        stored = json.dumps(self.storage())
        self.assertNotIn("51.12345", stored)
        self.assertNotIn("4.12345", stored)
        self.assertNotIn("routeTimes", stored)

    def test_simulated_drive_conflict_protection(self):
        self.open(sync=True)
        self.fixtures()
        p = self.page
        p.locator("#syncPanel summary").click()
        p.locator("#syncClient").fill("synthetic-test.apps.googleusercontent.com")
        p.locator("#syncConnect").click()
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        self.assertEqual(len(json.loads(self.remote)["items"]), 8)
        self.assertNotIn("SYNTHETIC_TOKEN", self.remote)
        p.locator('[data-type="food"]').click()
        p.locator("#listBtn").click()
        p.locator('#list [data-action="fav"]').first.click()
        # Playwright's locator expectation wacht op een werkelijk gewijzigde hash.
        previous = json.loads(self.remote)
        # Wacht op remote PATCH via korte begrensde poll die Playwright events afhandelt.
        for _ in range(100):
            if self.patches == 1:
                break
            p.wait_for_timeout(100)
        self.assertEqual(self.patches, 1)
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        self.assertNotEqual(json.loads(self.remote), previous)
        remote = json.loads(self.remote)
        remote["items"][0]["raw"]["Liked"] = "TEST externe wijziging"
        self.remote = json.dumps(remote)
        p.locator("#syncNow").click()
        expect(p.locator("#syncStatus")).to_contain_text("Cloudbestand wijkt af")
        expect(p.locator("#syncRead")).to_be_enabled()
        self.assertEqual(self.patches, 1, "Conflict mag niets overschrijven")
        self.assertNotIn("TEST externe wijziging", json.dumps(self.storage()))
        self.assertNotIn("SYNTHETIC_TOKEN", p.evaluate("JSON.stringify(localStorage)"))

    def test_simulated_settings_sync_roundtrip(self):
        self.open(sync=True)
        self.fixtures()
        p = self.page
        # Fictieve begininstelling, nog voordat Google verbonden is.
        p.locator("#settingsBtn").click()
        p.locator("#pinSize").select_option("26")
        p.locator("#closeSettings").click()
        p.locator("#syncPanel summary").click()
        p.locator("#syncClient").fill("synthetic-test.apps.googleusercontent.com")
        p.locator("#syncConnect").click()
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        expect(p.locator("#syncConnect")).to_be_enabled()
        initial = json.loads(self.remote)
        self.assertEqual(initial["settings"]["size"], 26)
        # Gebruiker verandert uitsluitend markergrootte; geen handmatige sync.
        p.locator("#settingsBtn").click()
        p.locator("#pinSize").select_option("44")
        p.locator("#closeSettings").click()
        for _ in range(100):
            if self.patches == 1:
                break
            p.wait_for_timeout(100)
        self.assertEqual(self.patches, 1)
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        expect(p.locator("#syncConnect")).to_be_enabled()
        uploaded = json.loads(self.remote)
        expected = json.loads(json.dumps(initial))
        expected["settings"]["size"] = 44
        self.assertEqual(uploaded, expected)
        self.assertEqual(self.storage()["settings"]["size"], 44)
        # Externe bewerker zet de oorspronkelijke instelling terug.
        self.remote = p.evaluate("(data) => JSON.stringify(data, null, 2)", initial)
        p.locator("#syncNow").click()
        expect(p.locator("#syncStatus")).to_contain_text("Cloudbestand wijkt af")
        expect(p.locator("#syncRead")).to_be_enabled()
        self.assertEqual(self.patches, 1)
        self.assertEqual(self.storage()["settings"]["size"], 44)
        # Annuleren bewaart alle lokale data en laat conflict staan.
        p.once("dialog", lambda dialog: dialog.dismiss())
        p.locator("#syncRead").click()
        self.assertEqual(self.storage()["settings"]["size"], 44)
        expect(p.locator("#syncRead")).to_be_enabled()
        # Bewust laden: controleer download EN opgeslagen herstelkopie.
        p.once("dialog", lambda dialog: dialog.accept())
        with p.expect_download() as dl:
            p.locator("#syncRead").click()
        self.assertEqual(json.loads(dl.value.path().read_text(encoding="utf-8")), uploaded)
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        expect(p.locator("#syncConnect")).to_be_enabled()
        backup = p.evaluate("(key) => JSON.parse(localStorage.getItem(key + '-drive-sync-v1-before-restore'))", KEY)
        self.assertEqual(backup, uploaded)
        self.assertEqual(self.storage(), initial)
        self.assertEqual(json.loads(self.remote), initial)
        self.assertEqual(self.patches, 1, "Externe cloudversie mag niet worden overschreven")
        p.locator("#settingsBtn").click()
        expect(p.locator("#pinSize")).to_have_value("26")
        p.locator("#closeSettings").click()
        p.reload(wait_until="load")
        self.assertEqual(self.storage(), initial)
        self.count("8 items", "6 plekken")

    def test_simulated_reconnect(self):
        self.open(sync=True)
        self.fixtures()
        p = self.page
        p.locator("#syncPanel summary").click()
        p.locator("#syncClient").fill("synthetic-test.apps.googleusercontent.com")
        p.locator("#syncConnect").click()
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        expect(p.locator("#syncConnect")).to_be_enabled()
        self.assertEqual(p.evaluate("oauthPrompts"), ["select_account"])
        original = self.remote
        p.locator("#syncConnect").click()
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        expect(p.locator("#syncConnect")).to_be_enabled()
        self.assertEqual(p.evaluate("oauthPrompts"), ["select_account"])
        p.reload(wait_until="load")
        self.count("8 items", "6 plekken")
        expect(p.locator("#syncStatus")).to_contain_text("Verbind Google")
        self.assertEqual(p.evaluate("oauthPrompts"), [])
        p.locator("#syncPanel summary").click()
        p.locator("#syncNow").click()
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        expect(p.locator("#syncConnect")).to_be_enabled()
        self.assertEqual(p.evaluate("oauthPrompts"), [""])
        p.evaluate("syncExpiry = Date.now() - 1")
        p.locator("#syncNow").click()
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        expect(p.locator("#syncConnect")).to_be_enabled()
        self.assertEqual(p.evaluate("oauthPrompts"), ["", ""])
        p.locator("#syncAccount").click()
        expect(p.locator("#syncStatus")).to_contain_text("Gesynchroniseerd")
        expect(p.locator("#syncConnect")).to_be_enabled()
        self.assertEqual(p.evaluate("oauthPrompts"), ["", "", "select_account"])
        self.assertEqual(self.patches, 0)
        self.assertEqual(self.remote, original)
        self.assertNotIn("SYNTHETIC_TOKEN", p.evaluate("JSON.stringify(localStorage)"))

    def test_live_mobile_and_desktop(self):
        # Alleen publieke HTML. Alle data en externe antwoorden blijven synthetisch.
        self.open(live=True)
        self.fixtures()
        self.page.locator("#mapBtn").click()
        self.page.locator('[data-type="food"]').click()
        self.page.locator('[data-food="lunch"]').click()
        self.count("2 items", "1 plekken")
        expect(self.page.locator("#map .pin")).to_have_count(1)
        self.page.locator('[data-food="clear"]').click()
        self.count("5 items")
        self.no_overflow()
        self.page.screenshot(path=str(OUT / "live-mobiel.png"), full_page=True)
        self.check_errors()
        self.open(live=True, desktop=True)
        self.fixtures()
        self.page.locator("#mapBtn").click()
        expect(self.page.locator("#map .pin")).to_have_count(6)
        self.no_overflow()
        self.page.screenshot(path=str(OUT / "live-desktop.png"), full_page=True)

if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "source"
    names = unittest.defaultTestLoader.getTestCaseNames(Harness)
    names = [name for name in names if name.startswith("test_live_") == (mode == "live")]
    result = unittest.TextTestRunner(verbosity=2).run(unittest.TestSuite(Harness(name) for name in names))
    sys.exit(0 if result.wasSuccessful() else 1)
