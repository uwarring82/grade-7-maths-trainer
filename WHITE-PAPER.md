# A mathematics trainer for Grade 7

**White paper · Draft 0.3 for review · 30 November 2026**

A student calculates two prices correctly and then says both shops charge in proportion to the length bought. What should a trainer ask next? More arithmetic would give the student practice at something they have already done. Asking them to reconcile their calculations with their claim would tell us what they understand about proportionality.

We propose a trainer built around such decisions. Each lesson takes up one mathematical question, introduces the ideas needed to tackle it, gives practice, and returns to the question in a new setting. A topic author supplies the mathematics and the feedback. The framework supplies a familiar path through the lesson. **The first pilot topic is percentages and simple interest.** The German prototype is available in [the Prozentwerkstatt](docs/index.html). The two sketches below test the design against different kinds of mathematics. Either, both, or neither may feature in the eventual collection.

**Proposed pilot setting.** The working assumption is a German-language lesson for Year 7 at a Gymnasium in North Rhine-Westphalia. A student works independently while an adult observes and records any intervention. The repository maintainer coordinates topic authors and reviewers. Before selecting a topic, check the school’s teaching sequence against the NRW mathematics curriculum and ask which prerequisites the class has encountered. The English prompts below are editorial copy for review. Before the observed session, have a German-speaking teacher familiar with the class review the student prompts and feedback, particularly *um*, *auf*, *Prozentwert*, and *Prozentsatz*. [NRW mathematics curriculum, Gymnasium G9, Heft 3401 (2019)](https://lehrplannavigator.nrw.de/system/files/media/document/file/g9_m_klp_3401_2019_06_23_0.pdf)

## 1. What a student experiences

A topic opens with a question a student can understand before they know the formal vocabulary. The student can try an idea, ask to see an example, or say “I’m unsure.” A learner meeting the idea for the first time should be able to start from the example. A learner who recognises it should be able to try a challenge immediately.

| Moment | What the trainer invites the student to do | Author’s decision |
| --- | --- | --- |
| Enter | Predict, estimate, draw, or make a first attempt. | Choose a prompt that reveals something about prior knowledge. Decide what help is available immediately. |
| Make sense of the idea | Work through an example, change one feature, and predict the consequence. | Name the mathematical idea once the student has an example to attach it to. Make the reason for each worked step visible. |
| Connect two views | Move from a story to a graph, a construction to an inequality, or a diagram to a verbal argument. | Ask the student to identify what a particular feature in one view means in the other. |
| Practise and justify | Solve a fresh case independently, then explain a choice, repair an argument, or construct a counterexample. | Vary a feature on purpose. Include enough routine practice for the learner who needs it and a route onward for one who is ready. |
| Revisit | On a later visit, recognise when the idea applies and choose a representation. | Change the setting and remove cues that would give away the method. |

The sequence is a recommended route. After a worked example, return the student to a fresh problem. Anyone may try the independent task immediately. To skip the guided sequence, complete a fresh case and a checked justification item unaided. If either is difficult, offer help and a fresh attempt. Keep the original question within reach so students can revise their prediction and say what changed their minds.

## 2. What a topic author supplies

| Field | What a reviewer should be able to find |
| --- | --- |
| Question, goal, and prerequisites | The opening question in student language, an observable end goal, and the prior knowledge the first prompt assumes. |
| Representations | Two useful views and a specific action that connects them. A picture earns its place when the student can reason with it. |
| Exercises and solutions | A worked example, a task with some steps supplied, an independent case, and a later transfer prompt. Include expected reasoning and other valid approaches. |
| Feedback | At least one plausible wrong response, two possible explanations for it, a question that distinguishes them, and a route back to a fresh attempt. |
| Input and self-comparison | Specify what the student enters, which parts the page checks, and two short questions for comparing an open explanation with a sample. |
| Evidence | What a supported solution, an independent solution, and an explanation each demonstrate. Specify what the available response leaves uncertain. |

The distinction between **representation** and **exercise** matters for authors. A graph is a representation. Reading a value, sketching what happens next, and using the graph to refute a claim are three exercises with different intellectual demands. Listing “graph” in the lesson plan tells the reviewer little until the author supplies the verb.

EEF recommendations 1–3 support checking prior knowledge, connecting representations to the mathematics, and using worked examples to compare strategies. NCETM describes varying selected features while holding others constant. Changing one feature in the strip exercise is our application of that principle. Neither source evaluates this trainer.

**Prototype coverage.** The German percentage pilot checks numeric entries and selected reasons, and offers separate follow-up questions for selected errors involving reference quantities and discounts. Other wrong answers first identify a field for an unaided retry. Written and self-reported oral explanations use comparison statements. A teacher still needs to judge the explanations and whether a follow-up distinguishes the proposed causes in practice. The question and its diagram come first. Early practice shows a short explanation. At the end of each station, on selected diagnostic tasks, on the entry check and throughout mixed and revisit practice, students choose whether to open it. The summary distinguishes an explanation that was visible from an example a student opened. Neither observation establishes that the text was read. The entry check samples comparison of percentages. When opened on its own, it recommends either foundational practice or mixed tasks. In the nine-step guided round for the first observed session, all students move from the check to the two lamps so the observer sees them tackle the same price comparison. The notebook distinguishes an explicitly skipped step from a step opened without an answer. Students can resume at the first unsolved step. Completion of that check alone gives no evidence about solving for the part or the whole. The four revisit tasks have their own link for an adult to issue later.

## 3. Two examples for testing the framework

### Example A · When does doubling the length double the price?

The curricular connection is proportional relationships, especially the constant quotient across representations (NRW G9, first stage, Functions).

> Shop A charges €2 per metre. Shop B charges €1 per metre plus €3 per order. Three metres cost €6 at either shop. What would **one order of six metres** cost at each?

Capture the two predictions before displaying any explanation choices. Keep the student’s initial response visible during the follow-up.

| Response | Input | Next prompt | Interpretation and action |
| --- | --- | --- | --- |
| €12 at both shops | Two initial number fields, one fresh number, a revised six-metre prediction, then an optional order-count selection | *What would one metre cost at Shop B?* | €2 fits an inferred €2-per-metre rate. Ask the student to calculate a one-metre receipt from the stated prices if their six-metre answer persists. €4 shows the student can apply B’s rule at one metre. Either answer can have several causes. After either probe answer offer a fresh six-metre entry before giving a hint, saving “revised after probe” separately. For €4 ask, *When you wrote €12, how many orders did you picture?* One is consistent with doubling the total of a single order. Two suggests the student solved a different purchase. Offer one / two / unsure. Treat this retrospective self-report as tentative. Accept other amounts without assigning a cause. |
| The first follow-up leaves the difficulty unresolved | Guided receipt with ribbon subtotal, number of €3 fees, and total | *Build one receipt for six metres. Now build two receipts for three metres each.* | The keys are €6 + 1 × €3 = €9 for the single order and €3 + 1 × €3 = €6 on each smaller receipt. Counting fees is a hint. Record that support and invite a fresh attempt. |
| Correct totals, then endorses “both straight lines show proportional prices” | Two numbers, then a claim selection | *Compare each price per metre at three and six metres. Which shop keeps the same rate?* | A gives 2 and 2. B gives 2 and 1.5. Endorsing a displayed claim shows recognition only. The trainer cannot infer that the student spontaneously held that belief. |
| Only A selected | Structured reason selection or an optional written explanation | *How would you convince someone your reason works at every positive length?* | The constant rate suffices for A. A single counterexample suffices to reject B. Score the reason selection separately from the self-checked explanation. |

For a graphical argument, supply or construct the two price lines and the third line for ribbon alone at €1 per metre. Extend the price lines back to the price axis. A reaches €0 and B reaches €3. B’s intercept represents the fee in the pricing rule extrapolated to zero length. The shop’s policy for placing an empty order is unspecified.

**Later transfer.** Present the prompts separately, without lesson headings that disclose a method. Show follow-ups after the first attempt.

> A tank begins with 10 litres and gains 2 litres each minute. After four minutes it holds 18 litres. Mina predicts 36 litres after eight minutes. What do you predict?

The total is 26 litres. As a follow-up, ask what doubled. The water added rose from 8 to 16 litres.

> A square poster has sides of 4 cm. Each side is enlarged to 8 cm. Predict the new area in cm² and the new perimeter in cm. Submit both before seeing feedback.

Area grows from 16 to 64 cm², while perimeter grows from 16 to 32 cm. If the repeated initial number obscures the units in student testing, use 5 cm and 10 cm instead.

### Example B · Which three lengths can form a triangle?

The curricular connection is triangle construction and reasoning about its feasibility (NRW G9, first stage, Geometry 3–5). The triangle inequality is the idea explored through that construction.

> Hinge strips of lengths 2 and 3 at opposite ends of a base. Can their free ends meet above it? Try bases of 4, 6, 5, 1, and 0.5 units.

“I’m unsure” opens the base-4 construction with one hinge positioned. Join the free ends, then predict before changing the base. At 6 a gap remains. At 0.5 even the farthest tip of the shorter strip lies within 2.5 units of the longer strip’s hinge. Settle the two flat cases by exact length: 2 + 3 = 5 and 1 + 2 = 3. A thin sliver caused by hinge play can be misleading.

The two views are the construction and the inequality. Paper, drawing, and screen are alternative media for the construction. The longest side must be shorter than the other two together. For positive lengths sorted as *a ≤ b ≤ c*, the criterion is *a + b > c*.

> Guided case: two sides measure 3 and 5. If the third side is longest, it must be shorter than __. If 5 is longest or tied for longest, 3 plus the third side must exceed __. Which lengths work?

The blanks are 8 and 5. Together the cases give 2 < x < 8.

> Independent case: two sides measure 4 and 7. Enter the smallest and largest whole-number lengths possible for the third. How do you know every length in between works?

| Input | Possible reading | Next prompt |
| --- | --- | --- |
| Minimum 3, maximum 11 | Both flat boundaries included | *At either endpoint, which side equals the sum of the other two?* |
| Minimum 1, maximum 10 | Upper bound recognised, lower bound overlooked | *Could strips of lengths 1 and 4 reach across a base of 7?* |
| Minimum 4, maximum 10 | Correct bounds | *Write the two inequalities that any value between the bounds satisfies.* Compare the explanation with 4 + x > 7 and 4 + 7 > x. The remaining inequality holds for every positive x. |

Asking for two endpoints signals that the answers form a continuous range of integers. The entries alone leave open whether the learner discovered that fact or can justify completeness.

## 4. What the browser can tell us

The proposed static page checks numbers, structured receipts, and selections. The percentage pilot keeps drafts, first and checked answers, explanations, self-assessments and help used in the current tab’s session storage. Reloading the tab restores the notebook. Its printable summary might say “Calculated independently · recognised a valid reason after a hint · explanation self-checked.” A student can show this screen to an adult. Students can print the notebook or clear it explicitly. If the browser blocks session storage, the page keeps work in memory and advises students to print before reloading.

For explanations, invite students to write or say their reasoning **before** revealing an argument or checklist. Mark checklist responses as self-reported. A skipped explanation means the session yielded no evidence of that reasoning. An observer can record an argument given unprompted and distinguish it from one elicited by a follow-up.

## 5. A first student session

**Topic and workload.** The first prototype covers percentage and interest calculations. The first and second reviewers checked the ribbon arithmetic, including the AI-drafted appendix. Track authoring, mathematical review, German-language review, implementation, and device testing separately for scheduling. Human preparation time for a new lesson remains unmeasured.

**Proposed pilot.** Start with three to five students working individually. Explain the observation to each student and family, seek their agreement, and agree arrangements with the school for a school session. Record the prompt, help used, and what the student did next, without names. Keep notes outside the public repository. Offer numerical or keyboard alternatives to dragging. An adult supplies a separate revisit link on a later day and notes the interval. The page needs no persistent student identifier.

Student work stays in the browser tab’s session storage. The lesson sends no answers or analytics and uses no accounts. GitHub Pages itself records visitor IP addresses for security. Check the deployed page against the intended data handling before inviting students. [GitHub Pages data collection](https://docs.github.com/en/pages/getting-started-with-github-pages/what-is-github-pages#data-collection)

| Observation that would challenge the design | Revision to try |
| --- | --- |
| Students skip explaining when the observer stays silent, but readily explain aloud afterward. | Shorten the prompt and offer a diagram or sentence starter. Compare spontaneous and prompted reasoning on the next task. |
| A student fixes the receipt after a hint, then again doubles the entire tank volume. | Revisit the relation between the initial amount and the amount added. Try a fresh context before concluding the idea transferred. |
| A student explains the geometry correctly on paper but cannot enter the same answer on the device. | Revise the controls and test the same mathematical task again. |

A small first trial can identify revisions. Estimating learning gains would require a separate evaluation.

## Appendix · Completed author sheet for the ribbon example

| Authoring field | Material for this lesson |
| --- | --- |
| Question, goal, prerequisites | *Both shops charge €6 for three metres. What will each charge for one order of six metres?* By the end, the student can decide which price is proportional for all positive lengths and give a reason covering every length. Assume whole-number multiplication, addition, and familiarity with metres and euros. For the graph route, first offer a labelled point and practise reading its coordinates. The table and receipt route is available throughout. |
| Representations and connecting action | Show a receipt and a labelled graph with length horizontally and price vertically. Supply the €1-per-metre ribbon-only line. At four metres, mark €4 on this line and €7 on B’s full-price line. *Which entry on the receipt accounts for the vertical gap?* Select ribbon, order fee, or total. Expected answer: order fee (€3). Provide the same two values in a keyboard-readable table. |
| Worked and partly worked tasks | “I’m unsure” opens the three-metre receipts. A: 3 × €2 = €6. B: 3 × €1 + €3 = €6. Explain why one order attracts one fee, then ask for a prediction at six metres. For guided practice, show B’s five-metre ribbon subtotal of €5. *Complete the receipt for one order.* Inputs: number of fees and final total. Key: 1 and €8. |
| Independent task and justification | *What does one seven-metre order cost at each shop? Which shop has a price proportional to length?* Check two amounts (€14 and €10) and a choice of A only / B only / both / neither. Offer all students the same reasons: both graphs are straight lines, each extra metre adds the same amount within each shop, only A keeps price divided by length constant, or the prices agree at three metres. The gate requires both correct prices, A only, and the constant-quotient reason without help. A checked selection establishes recognition of the argument. |
| Feedback and route back | For €12 at both shops, use the one-metre probe in §3 before revealing a receipt. For a missing fee, compare the three-metre receipts. For duplicated fees, contrast one six-metre order (€9) with two three-metre orders (€12). Then try one eight-metre order at each shop (€16, €11). A student may ask for the example at any point. |
| Transfer | On a separate revisit link, show the tank prediction and the square poster in §3. Accept any representation. Check the three numeric predictions (26 litres, 64 cm², and 32 cm). Invite a student-generated reason before displaying a sample. |
| Evidence and self-comparison | Preserve the initial prediction for this visit. Separate unaided numbers, a recognised reason, and any explanation the student produced. After showing a sample, ask *Did I say what stays constant at A? Did I explain why my reason covers every positive length?* Record each yes/no as self-reported. An observer can note a novel valid argument even when it uses different words. |

## References

- Education Endowment Foundation (2017). *Improving Mathematics in Key Stages 2 and 3*, first edition, recommendations 1–3. Accessed 30 November 2026. [Report and recommendations](https://educationendowmentfoundation.org.uk/education-evidence/guidance-reports/maths-ks-2-3)
- National Centre for Excellence in the Teaching of Mathematics. *Five Big Ideas in Teaching for Mastery*, web edition, sections on representation and variation. Framework first published in 2017. Accessed 30 November 2026. [NCETM framework](https://www.ncetm.org.uk/teaching-for-mastery/mastery-explained/five-big-ideas-in-teaching-for-mastery/)

## Questions for the next review

1. Walk through a €12/€12 answer followed by €4. Where would a browser still need to record uncertainty?
2. Try the independent route and the “I’m unsure” route using the appendix. Could either student pass simply by copying an answer already displayed?
3. Fill the author sheet for an unrelated topic and time it. Which field takes the most judgement?
4. Which observed student action would lead you to change the framework before expanding it?
