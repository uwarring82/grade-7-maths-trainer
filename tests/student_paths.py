"""Exercise the public UI with answers derived from the student prompts.

Run with Python Playwright and Chromium. CHROMIUM_EXECUTABLE can select a local build.
"""
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import expect, sync_playwright

URL = (Path(__file__).resolve().parents[1] / "docs" / "index.html").as_uri()
# One row per task, one entry per visible answer field, in display order.
CASES = [
    [[65], [3/5*100], ["7/20", 7/20, 7/20*100], ["1/8"], [6/2000*1000, 6/2000*100]],
    [[72/10, 72*.3, 72], [75, 56*.75], [35*.4, 90*.4], [9/45*100, 45/9], [64/2, 64*.75]],
    [["Grundwert", "Prozentwert", "Prozentsatz"], [140*.1, 140*.05, .35, 140*.35],
     [12/32*100], [27/.45, 27/.45-27], [90, 90*.3], [9/.3, 18/.3, 27/.3]],
    [[25, 360/4], [360*.4, 360*.35, 360*.25], [108/360*100, 150*108/360], [360*.45]],
    [[80*.7, 80*.3], [68/.85, 68/.85-68], [39+13, 13/52*100, 39/52*100],
     ["A", 74-96*.75], [60, 60*.8]],
    [[240*.15, 240*1.15], [125-100, 48*1.25], [78/1.2], [150*1.2, 150*1.2*.8, 1.2*.8]],
    [[600*.025, 600*1.025], [18/.04], [28/800*100], [900*.04*5/12, 900*.04*75/360]],
    [["gleich weit", 18/24*100], [8**2, 4*8],
     [66/.88, "66 Liter entsprechen 88 % der Anfangsmenge."], ["zweite Anlage", 8-1200*.02*90/360],
     [76*.75]],
    [[45*.6], [(2*3)**2, 4*2*3], [84/.7], [750*.024*4/12]]
]


def enter(locator, value):
    if locator.evaluate("el => el.tagName") == "SELECT":
        locator.select_option(str(value))
    else:
        text = format(value, ".10g") if isinstance(value, (float, int)) else value
        if locator.get_attribute("type") != "range":
            text = text.replace(".", ",")
        locator.fill(text)


with TemporaryDirectory() as tmp, sync_playwright() as playwright:
    browser = playwright.chromium.launch(executable_path=os.getenv("CHROMIUM_EXECUTABLE"),
                                         args=["--no-sandbox"])
    context = browser.new_context(viewport={"width": 390, "height": 844}, has_touch=True)
    page = context.new_page()
    errors = []
    page.on("pageerror", lambda exc: errors.append(str(exc)))
    page.goto(URL)
    assert page.locator(".tile").count() == 8

    def visit(route):
        page.goto(URL + "#" + route)

    def answers(*values):
        assert page.locator(".fields > div").count() == len(values)
        for index, value in enumerate(values):
            enter(page.locator(f"#a{index}"), value)

    def submit():
        page.locator("#solve button:not([type])").click()

    def reset():
        visit("bilanz")
        if page.locator("#clear-work").count():
            page.once("dialog", lambda dialog: dialog.accept())
            page.locator("#clear-work").click()
        assert not page.locator("tbody tr").count()

    examples = set()
    for i, tasks in enumerate(CASES, 1):
        for j, values in enumerate(tasks, 1):
            visit(f"station/{i}/{j}" if i <= 8 else f"wiedersehen/{j}")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            lesson = page.locator(".mini-lesson")
            example = page.locator("#task-example")
            assert lesson.is_visible()
            assert page.locator(".card > :first-child").get_attribute("class") == "prompt"
            independent = i >= 8 or j == len(tasks) or (i, j) in {(3, 3), (5, 1), (5, 2), (6, 3)}
            assert lesson.evaluate("el => el.tagName") == ("DETAILS" if independent else "SECTION")
            assert not example.locator("p").first.is_visible()
            example.locator("summary").tap()
            text = example.locator("p").last.inner_text()
            assert text.strip() and text not in examples
            examples.add(text)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            example.locator("summary").tap()
            answers(*values)
            if page.locator("#oral").count():
                page.locator("#oral").check()
            submit()
            assert page.locator(".feed.ok").count(), (i, j, values)
    visit("bilanz")
    assert page.locator("tbody tr").count() == 42
    assert not page.locator('a[href^="#wiedersehen"]').count()
    reset()

    visit("station/5/1")
    answers(56, 56)
    submit()
    assert page.locator("#reason").evaluate("el => el === document.activeElement")
    assert not page.locator("#probe").count()
    page.locator("#reason").fill("Ich vergleiche die Preisschilder.")
    submit()
    assert "Angebot B" in page.locator('label[for="probe"]').inner_text()
    enter(page.locator("#probe"), 30)
    page.reload()
    assert page.locator("#probe").input_value() == "30"
    assert page.locator("#reason").input_value() == "Ich vergleiche die Preisschilder."
    page.locator("#probeBtn").click()
    submit()
    assert not page.locator("#probe").count() and page.locator("#solution").is_visible()
    answers("56 €", "24 €")
    submit()
    page.locator("#ref0").select_option("ja")
    visit("bilanz")
    assert page.locator("tbody").inner_text().count("(richtig)") == 1

    for a, b, reply in [(24,24,70), (24,56,"Lampe A"), (50,30,8), (56,30,30)]:
        reset()
        visit("station/5/1")
        answers(a,b)
        page.locator("#oral").check()
        submit()
        enter(page.locator("#probe"), reply)
        page.locator("#probeBtn").click()
        assert "Das stimmt" in page.locator("#help").inner_text()

    for route, values in [("5/2", [78.20,10.20]), ("6/3",[62.40]),
                          ("8/3",[73.92,"66 Liter entsprechen 88 % der Anfangsmenge."])]:
        visit("station/"+route)
        answers(*values)
        if page.locator("#oral").count():
            page.locator("#oral").check()
        submit()
        enter(page.locator("#probe"), "Menge vorher" if route == "8/3" else "alter Preis")
        page.locator("#probeBtn").click()
        assert "Das stimmt" in page.locator("#help").inner_text()

    visit("station/1/3")
    answers("7/20","7/20",35)
    submit()
    assert "Zahl mit Komma" in page.locator("#msg").inner_text()
    assert not page.locator("#solution").count()
    answers("7/20","0,35",35)
    submit()
    visit("bilanz")
    decimal_row = page.locator("tr", has_text="Drei Schreibweisen").inner_text()
    assert "nach Korrektur · mit Kurzerklärung" in decimal_row and "Hinweis" not in decimal_row

    visit("kurzcheck")
    assert not page.locator("#task-example p").first.is_visible()
    answers(18/30*100, 24/40*100, "beide","Beide Brüche lassen sich auf 3/5 kürzen.")
    page.locator("#reason").fill("Beide Brüche ergeben drei Fünftel.")
    submit()
    assert page.locator('#next a').first.get_attribute('href') == '#station/8/2'
    page.locator("#ref0").select_option("ja")
    visit("bilanz")
    text = page.locator("tbody").inner_text()
    assert "undefined" not in text and "Ich habe beide Anteile bestimmt. ja" in text
    page.pdf(path=str(Path(tmp) / "lernzettel.pdf"))

    reset()
    visit("kurzcheck")
    page.locator("#task-example summary").tap()
    answers(60, 60, "beide", "Beide Brüche lassen sich auf 3/5 kürzen.")
    submit()
    assert page.locator("#next a").first.get_attribute("href") == "#station/1/1"
    visit("bilanz")
    assert "mit Aufgabenbeispiel" in page.locator("tbody").inner_text()

    visit("station/1/2")
    page.locator("#percentNumber").fill("60")
    assert page.locator("#a0").input_value() == "60"
    visit("station/4/4")
    page.locator("#angleNumber").fill("161")
    page.locator("#more").tap()
    assert page.locator("#a0").input_value() == "162"
    page.locator("#less").tap()
    page.locator("#a0").focus()
    page.keyboard.press("ArrowRight")
    assert page.locator("#angleNumber").input_value() == "162"

    # Guided first success and an unaided station finale have different outcomes.
    visit("station/1/1")
    answers(65)
    submit()
    visit("station/1/5")
    answers(3, "0,3")
    submit()
    visit("bilanz")
    assert "mit Kurzerklärung" in page.locator("tr", has_text="Einen Anteil schätzen").inner_text()
    assert "selbstständig" in page.locator("tr", has_text="Promille lesen").inner_text()

    def verify_scale(route):
        visit(route)
        page.locator("#hint").click()
        for width in (320, 390, 960):
            page.set_viewport_size({"width": width, "height": 844})
            for scale in page.locator(".ruler .marks").all():
                boxes = [label.bounding_box() for label in scale.locator("span").all()]
                assert len(boxes) == 3
                for left, right in zip(boxes, boxes[1:]):
                    assert (left["x"] + left["width"] <= right["x"] or
                            left["y"] + left["height"] <= right["y"] or
                            right["y"] + right["height"] <= left["y"]), (route, width, boxes)
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        page.set_viewport_size({"width": 390, "height": 844})

    verify_scale("station/5/2")
    verify_scale("station/8/3")
    for amount in ("75 Liter", "75 l", "75"):
        answers(amount, "66 Liter entsprechen 88 % der Anfangsmenge.")
        page.locator("#oral").check()
        submit()
        assert page.locator(".feed.ok").is_visible()

    visit("bilanz")
    before = page.locator("tbody").inner_text()
    page.reload()
    assert page.locator("tbody").inner_text() == before
    other = page.context.new_page()
    other.goto(URL + "#bilanz")
    assert not other.locator("tbody tr").count()
    other.close()
    page.once("dialog", lambda dialog: dialog.dismiss())
    page.locator("#clear-work").click()
    assert page.locator("tbody").inner_text() == before
    reset()
    page.reload()
    assert not page.locator("tbody tr").count()

    # Start with a concrete estimate, then keep the route across reloads.
    visit("")
    page.set_viewport_size({"width": 320, "height": 720})
    page.get_by_role("link", name="Startrunde beginnen").tap()
    expect(page.locator(".kicker")).to_contain_text("1 von 9")
    answers(65)
    submit()
    page.locator("#next a").tap()
    page.reload()
    expect(page.locator(".kicker")).to_contain_text("2 von 9")
    visit("")
    page.get_by_role("link", name="Startrunde fortsetzen").tap()
    for step in range(2, 10):
        expect(page.locator(".kicker")).to_contain_text(f"{step} von 9")
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
        if step == 8:
            page.locator("#hint").tap()
            scale = page.locator(".ruler")
            assert "? %" in scale.inner_text() and "88 %" not in scale.get_attribute("aria-label")
        page.get_by_role("button", name="Aufgabe überspringen").tap()
    expect(page.locator("h1")).to_have_text("Mein Lernzettel")

    page.reload()
    expect(page.locator("tbody tr").filter(has_text="übersprungen")).to_have_count(8)
    expect(page.locator("tbody tr").filter(has_text="übersprungen").filter(has_text="Hinweis")).to_have_count(1)
    resume = page.get_by_role("link", name="Startrunde fortsetzen")
    expect(resume).to_have_attribute("href", "#startrunde/2")
    resume.tap()
    expect(page.locator(".kicker")).to_contain_text("2 von 9")
    gate = [60, 60, "beide", "Beide Brüche lassen sich auf 3/5 kürzen."]
    answers(50, 50, gate[2], gate[3])
    submit()
    expect(page.locator("#msg")).to_contain_text("Prüfe die Felder")
    for step, values in enumerate([gate, *CASES[4], CASES[7][2], CASES[7][4]], 2):
        expect(page.locator(".kicker")).to_contain_text(f"{step} von 9")
        answers(*values)
        if page.locator("#oral").count():
            page.locator("#oral").check()
        submit()
        expect(page.locator("#skip-step")).to_be_hidden()
        page.locator("#next a").tap()
    expect(page.locator("h1")).to_have_text("Mein Lernzettel")
    expect(page.locator("tbody")).not_to_contain_text("übersprungen")
    expect(page.locator("section[aria-label='Startrunde']")).to_contain_text("9 von 9 gelöst")
    visit("")
    expect(page.get_by_role("link", name="Startrunde abgeschlossen")).to_have_attribute("href", "#bilanz")
    reset()

    # A skipped first step, an opened second step, and seven unreached steps.
    visit("startrunde/1")
    page.locator("#skip-step").click()
    expect(page.locator(".kicker")).to_contain_text("2 von 9")
    visit("bilanz")
    expect(page.locator("tbody tr")).to_have_count(2)
    expect(page.locator("tr", has_text="Einen Anteil schätzen")).to_contain_text("übersprungen")
    expect(page.locator("tr", has_text="Kurzcheck")).to_contain_text("geöffnet")
    expect(page.locator("section[aria-label='Startrunde']")).to_contain_text("3, 4, 5, 6, 7, 8, 9")
    page.get_by_role("link", name="Startrunde fortsetzen").tap()
    expect(page.locator(".kicker")).to_contain_text("1 von 9")
    answers(65)
    visit("bilanz")
    expect(page.locator("tr", has_text="Einen Anteil schätzen")).to_contain_text("in Arbeit")
    reset()

    for route, expected in [("startrunde/1", 30), ("station/2/1", 40),
                            ("station/3/1", 20), ("station/4/1", 180),
                            ("startrunde/5", 40), ("station/6/1", 20), ("station/7/1", 5)]:
        visit(route)
        page.locator("#warmup summary").tap()
        field = page.locator("#warm-answer")
        field.fill("999")
        page.locator("#warm-form button").tap()
        expect(page.locator("#warm-feedback")).to_contain_text("Versuche es noch einmal")
        field.fill(str(expected))
        field.press("Enter")
        expect(page.locator("#warm-feedback")).to_contain_text("Das stimmt")
        page.reload()
        expect(field).to_have_value(str(expected))
        expect(page.locator("#warm-feedback")).to_contain_text("Das stimmt")
        assert not page.locator("#msg .ok").count()
        assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
    reset()

    blocked = browser.new_context()
    blocked.add_init_script("Object.defineProperty(window, 'sessionStorage', {get() {throw new Error('blocked')}})")
    no_store = blocked.new_page()
    no_store.on("pageerror", lambda exc: errors.append(str(exc)))
    no_store.goto(URL + "#station/1/1")
    assert "vor dem Neuladen" in no_store.locator("#storage-note").inner_text()
    no_store.locator("#a0").fill("65")
    no_store.locator("#solve button").first.click()
    assert no_store.locator(".feed.ok").is_visible()
    blocked.close()
    assert not errors, errors
    print("42 task cases, entry check, help tracking, scales, input formats and session restore passed.")
