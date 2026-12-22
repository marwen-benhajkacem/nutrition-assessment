# Zero Family Clinic | Nutrition visit

[Open the form and clinician review](https://marwen-benhajkacem.github.io/nutrition-assessment/) · Fictional case 07

For offline use, download the project and open index.html in a browser. No server or install is needed. Select **Review with the dietitian** to see the visit. Edit a value and review again, or start a blank form. Use fictional data only. The two screens share a session and have no access controls. Reloading clears edits. A typed signature is for demonstration only.

## What I would ask first

Hedi lost 6 kg without trying. He says his dentures hurt and he eats less. I would ask which foods he has stopped eating and when that started. Two meals a day and a weekly food count do not tell me his portion sizes or his protein intake.

## Three prompts for the dietitian

1. **Weight history.** If the patient reports unintended loss and has lost at least 5% in six months, review the change. If either weight is missing, ask for it first. Hedi lost 6 / 74 × 100 = 8.1%. The threshold uses the lower edge of the 5–10% weight-loss band in BAPEN's MUST. This is one prompt, not a full screening score or a diagnosis.
2. **Eating.** If appetite has decreased or chewing is difficult, ask what gets in the way of eating. Group both answers into one conversation. Hedi reports both.
3. **Access to meals.** If there was a fall in the last six months, ask whether shopping, cooking or getting to meals has changed. A patient without a sensor can still trigger this prompt.

The last two are prototype questions that need review by a dietitian. No prompt sends advice or changes a care plan.

## What the insole adds

I used 25 November 2026 as the last day of the visit summary. The visit time is unknown, so the summary assumes end of day. The file covers 90 consecutive dates. Four came after the visit, six had no wear and two had just three hours. Missing readings stay missing. I chose eight hours as a practical comparison filter. Any cutoff above 3 and up to 9.4 hours gives the same records here.

| Period | Included days | Mean recorded steps/day |
|---|---:|---:|
| September | 28 | 4,657 |
| October | 28 | 1,719 |
| 1–25 November | 22 | 2,754 |

The fall was recorded on 1 October. November improved over October, but the average was still 40.9% below September, calculated before rounding. Wear time varies. This comparison cannot establish that the fall caused the change.

The CSV has no patient identifier. It is linked only to the supplied example by the case instructions. A real system would need a verified device assignment. The optional Python script rebuilds the embedded readings from this specific CSV using the standard library. Run `python3 build.py` in this folder. The browser computes the means and prompts locally.

## DNA decision

I left GeneStep out of the form, storage and rules. The report is labelled wellness only and uses a partial name. I would ask what Hedi wants to understand before discussing it. ACTN3 does not establish an individual protein requirement here. Neither the VDR nor MTHFR entry measures current nutrient levels. I would not trigger tests, supplements or a diet from these entries. If a clinical question remains, the clinician can decide whether confirmation would change care.

## Spot the mistakes

| Mistake | Why it matters and what I would change |
|---|---|
| Treating ACTN3 XX as proof of a 30% increase | The report itself labels the evidence limited. Leave this claim out of the rules. |
| Automatically setting 1.6 g/kg/day | A relative increase cannot yield that absolute target without a baseline. Portions and relevant clinical history are missing. Leave the target unset for the dietitian. |
| Keeping identifiers beside genetic results for convenience | This exposes sensitive information during routine lookup. Do not import DNA here. If needed later, require a defined purpose, consent, separate restricted storage and a coded link. |
| Sending the plan directly | The patient could receive unchecked advice. Show the reasons for review and leave the decision and communication to the dietitian. |
| Dismissing the weight change as normal ageing | The loss was unintended and amounts to 8.1% over six months. Confirm the history and assess it even with a current BMI of 23.0 kg/m². |

## Try it for real

[Hedi walkthrough — three potential obstacles](./walkthrough.md)

## References

- [BAPEN, MUST explanatory booklet, weight loss section](https://www.bapen.org.uk/pdfs/must/must_explan.pdf#page=12)
- [NICE CG32, section 1.2, screening and clinical concerns](https://www.nice.org.uk/guidance/cg32/chapter/Recommendations)
- [FDA, direct-to-consumer tests and interpretation](https://www.fda.gov/medical-devices/in-vitro-diagnostics/direct-consumer-tests)
