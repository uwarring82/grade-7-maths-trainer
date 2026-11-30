"""Exercise the public UI with answers derived from the student prompts.

Run with Python Playwright and Chromium. CHROMIUM_EXECUTABLE can select a local build.
"""
import os
from pathlib import Path
from tempfile import TemporaryDirectory

from playwright.sync_api import sync_playwright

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
    page = browser.new_page(viewport={"width": 390, "height": 844}, has_touch=True)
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
        page.once("dialog", lambda dialog: dialog.accept())
        page.reload()

    examples = set()
    for i, tasks in enumerate(CASES, 1):
        for j, values in enumerate(tasks, 1):
            visit(f"station/{i}/{j}" if i <= 8 else f"wiedersehen/{j}")
            assert page.evaluate("document.documentElement.scrollWidth <= innerWidth")
            lesson = page.locator(".mini-lesson")
            example = page.locator("#task-example")
            assert lesson.is_visible()
            independent = i >= 8 or (i, j) == (5, 1)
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
        enter(page.locator("#probe"), "Anfangswert")
        page.locator("#probeBtn").click()
        assert "Das stimmt" in page.locator("#help").inner_text()

    visit("station/1/3")
    answers("7/20","7/20",35)
    submit()
    assert "Dezimalzahl" in page.locator("#msg").inner_text()
    assert not page.locator("#solution").count()
    answers("7/20","0,35",35)
    submit()
    visit("bilanz")
    assert "nach Korrektur" in page.locator("tbody").inner_text()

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

    # A cancelled native reload keeps the notebook, a confirmed reload discards it.
    visit("bilanz")
    before = page.locator("tbody").inner_text()
    kinds = []
    def cancel(dialog):
        kinds.append(dialog.type)
        dialog.dismiss()
    page.once("dialog", cancel)
    page.evaluate("setTimeout(() => location.reload(), 0)")
    page.wait_for_function("document.readyState === 'complete'")
    assert kinds == ["beforeunload"]
    assert page.locator("tbody").inner_text() == before
    reset()
    assert not page.locator("tbody tr").count()
    assert not errors, errors
    print("42 independent task cases, entry check and interaction regressions passed.")
