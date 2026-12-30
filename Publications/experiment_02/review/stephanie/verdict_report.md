# Verdict report: adversarial review of the Method A discrepancies (Stephanie set)

**Scope.** These are the 54 case×feature items (D01–D54) where at least one LLM (llama = meta/llama-3.3-70b-instruct, mistral = mistralai/mistral-large-3-675b-instruct-2512) disagreed with the human labeler. Each item was judged against `codebook.md` as written and the opinion text in `text/<case_id>.txt`, which is the only source of truth. The three advocate briefs were read as partisan inputs. I checked every decisive quotation against the opinion text. Line numbers below refer to the pdftotext `-layout` files.

Machine-readable verdicts are in `verdicts.csv`.

## 1. Executive summary

### Verdict counts (54 items)

| Verdict | Count | Breakdown |
|---|---|---|
| `human` (human value correct) | **29** | Includes all 16 items from the three East Bay organizational-suit opinions (D21–D36). |
| `llm` (human value wrong) | **18** | Both LLMs right: 14. Llama only: 2 (D12, D42). Mistral only: 2 (D17, D47). |
| `unclear` (text and codebook do not settle it) | **7** | D09, D10, D11, D44, D46, D49, D51. |

There are 6 `right_value_bad_evidence` flags, where the party with the correct value cited evidence that does not support it:

- **llama** on D07 (it cited the unable-or-unwilling prong, not nexus), D20 (it cited extortion by *government* police), and D41 and D50 ("Not mentioned", although nexus is discussed or expressly reserved).
- **mistral** on D08 (its quote about the father staying in India and the country reports does not identify any persecutor).
- **human** on D16 (it cited a religion quote for a PSG label).

### Corrected accuracy

| Party | Correct / 47 decided items | Correct / 54 (unclear counted as wrong) | Correct / 330 cells (strict) | Correct / 323 cells (unclear cells excluded) |
|---|---|---|---|---|
| Human | 29 / 47 = **61.7%** | 29 / 54 = 53.7% | 305 / 330 = **92.4%** | 305 / 323 = 94.4% |
| Llama | 17 / 47 = **36.2%** | 17 / 54 = 31.5% | 293 / 330 = **88.8%** | 293 / 323 = 90.7% |
| Mistral | 38 / 47 = **80.9%** | 38 / 54 = 70.4% | 314 / 330 = **95.2%** | 314 / 323 = 97.2% |

**Assumption.** The 276 non-discrepant cells (30 cases × 11 features = 330, minus 54) are cells where all three parties agreed. They are counted as correct for everyone, but they were not re-verified. Unanimous errors are possible, so these figures are upper bounds, and they do not change the ranking. The 7 `unclear` items are either counted as wrong for all parties ("strict") or dropped from the denominator.

For comparison, if the human labels were taken as gold, llama would score 280/330 (84.8%) and mistral 302/330 (91.5%). After adjudication, mistral beats the human and llama does not.

Error counts on decided items:

| Party | Errors | Where they fall |
|---|---|---|
| Human | 18 | nexus 5; PSG 3; death threats 2; physical violence 2; non-government actor 2; credibility 1; asylum_requested 1; political opinion 1; one-year bar 1 |
| Llama | 30 | 16 of them in the organizational suits |
| Mistral | 9 | — |

### Top findings

1. **The human's largest systematic error is the nexus feature (5 of 18 errors).** The codebook requires that *the IJ or BIA found* nexus. The human coded nexus `true` in four cases:
   - D07 and D50: the agency never reached nexus and the court expressly reserved it for remand.
   - D41: the IJ found *no* nexus, and the court disagreed only conditionally ("if credible").
   - D47: a CAT-only case with no nexus element at all.

   In each case the human appears to have coded the court's view of the evidence, or the strength of the facts, as an agency finding. Conversely, the human missed an explicit IJ nexus finding stated in a single sentence in an FTCA opinion (D17, l.232-234).
2. **The human misses facts stated once, often in footnotes or background sentences.** Examples:
   - D04: "the IJ found Oscar to be not credible" (fn.5).
   - D12: "applied for asylum, withholding of removal, and protection under CAT" (l.295-297).
   - D19: "two decades of beatings" (l.191-192).
   - D17: the IJ nexus finding noted above.
   - D37: the "brother's former bosses" as private persecutors.
   - D08: Congress Party members as private actors, which the IJ and BIA themselves treated as non-governmental.

   In two items the human's own evidence contradicts the human's value:
   - D38: the human quotes "membership in a protected group (i.e., the family unit)" but codes PSG `false`.
   - D53: the human quotes "death threats and attempted abduction" for physical violence.
3. **Llama fails badly on non-petition cases.** In the three East Bay Sanctuary Covenant opinions (organizational APA suits with no petitioner, D21–D36), llama coded 16 features `true`. In 7 of them (D24, D26–D31) its "evidence" is the codebook definition copied verbatim or with "The Organizations" substituted. That is fabricated evidence that appears nowhere in the opinions. The rest are generic refugee-definition recitals or irrelevant quotes. Mistral and the human agreed on all 16. Leaving these cases out, llama is still only 17/31 on decided items.
4. **Both LLMs confuse other deadlines with the one-year asylum bar, and treat violence against relatives as violence against the petitioner.**
   - Deadlines: the 90-day motion-to-reopen deadline (D06, both LLMs) and the 30-day petition-for-review deadline (D54, llama).
   - Relatives: D39, D45 and D48 (llama), and D48 (mistral).

   Both LLMs also missed relief that is mentioned only in a footnote (D01 and D03: "his applications for withholding of removal or CAT protection"). Llama's boilerplate "Not mentioned in the opinion" is often literally false, even when its value is right (D07, D41, D50).
5. **Mistral is the most accurate party (9 errors).** Its errors are scattered omissions: D01, D03, D12, D13, D16, D20 (it missed the gang members), D06 (deadline), D48 (family violence), and D42 (it accepted an unspecified "threatening her" as a death threat). On nexus it is the best of the three: it correctly separates agency findings from the court's own reasoning in D07, D17, D41, D47 and D50.

### Systematic error patterns by party

**Human (Stephanie)**
- **Nexus is coded from the court's or the record's view, not the agency's finding:** D07, D41, D47, D50. An explicit IJ finding was missed in D17.
- **Single-sentence or footnote facts are missed:** D04, D12, D17, D19.
- **The non-government-actor feature is under-coded** when the persecutors are private but politically connected, or simply private: D08 and D37. On D51 (pro-regime paramilitaries) the human coded `false`, which is defensible, but I rule it unclear.
- **PSG is inconsistent.** The human coded PSG `true` where the opinion frames a family or spousal tie as a vehicle for imputed *political opinion* or as a target of political threats (D43, D52), but `false` where the IJ expressly analyzed a family-unit PSG (D38). In D16 the value is right, but the evidence is the religion quote.
- **The death-threat standard is inconsistent.** D05 ("come back 'for real'") was coded `false`, but D18 (gun shown, "We'll find you") and D42 (unspecified "threatening her") were coded `true`. I apply one standard to all three: a threat to kill must be described. Under that standard all three are `false`.
- **Some labels are unsupported or assumed:**
  - D14: "police mistreatment" coded as political opinion, though nothing political appears in the text.
  - D40: the one-year bar was "Assumed" from a motion-to-reopen filing requirement.
  - D44: the note "persecuted by family member" appears nowhere in the text. The item is unclear on other grounds anyway.
- **The human is strong on:**
  - the organizational cases (16/16);
  - deadline discrimination (D06, D54);
  - "inflicted on the petitioner" (D39, D45, D48);
  - footnote relief (D01–D03);
  - the nexus = agency-finding rule when the agency's finding was negative (D15).

**Llama**
- **The organizational rule-challenge cases are its worst failure:** 16 false positives, with fabricated or restated-definition evidence. It treats "the case concerns asylum" or "the opinion recites the refugee definition" as "the petitioner applied" or "the claim is based on the ground."
- **It confuses deadlines:** D06 (90-day motion to reopen) and D54 (30-day petition for review).
- **It counts violence against family or friends as violence against the petitioner:** D39, D45, D48.
- **It misses footnote and explicit relief:** D01, D02, D03, where it even missed a whole "B. Asylum" section. It also missed a positive partial credibility finding (D13).
- **It reads a concurrence as an agency nexus finding** (D15). It missed the explicit IJ nexus finding in D17, and it coded CAT-likelihood evidence as nexus in D47.
- **Its default "Not mentioned in the opinion" is unreliable as evidence.** It is literally false in D07, D10, D16, D41, D43, D50 and D53, even where the value is right.
- **Llama is strong on:** D04, D12, D37, D38, D42, and nexus in D07, D41 and D50 (right value, weak reasons).

**Mistral**
- **It is conservative and accurate.** It made no false positives in the organizational cases, and it handled nexus best.
- **Its misses:**
  - footnote relief (D01, D03), an explicit "applied for asylum" (D12), and a positive partial credibility finding (D13);
  - waived PSG arguments (D16);
  - gang members in Mexico (D20, where it answered "Not mentioned", which is false).
- **Its affirmative errors:** the deadline confusion (D06), family violence (D48), and an unspecified threat taken as a death threat (D42).
- **Its evidence is occasionally unresponsive even when its value is right** (D08).

### Codebook ambiguities to fix before more labeling

1. **Cases with no individual petitioner** (organizational APA suits such as East Bay; an FTCA damages suit such as Ibarra-Perez). Add an explicit `not_applicable` value, or a rule that every feature is `false` when no individual's claim is adjudicated. Also say whether "petitioner" covers a plaintiff's own earlier immigration case described in background (D17, D19, D20).
2. **"Applied for" / "sought" relief.** Specify whether to count:
   - relief abandoned on appeal (D12) or waived before the BIA (D16, where CAT is also listed as waived);
   - relief mentioned only in a footnote as "not at issue" (D01, D03);
   - relief sought only through a motion to reopen (D06, D40) or a reasonable-fear or credible-fear screening;
   - relief that can only be inferred from posture, as in rehearing orders that never name the relief (D10, D11).

   The current text does not resolve any of these.
3. **"Explicit credibility finding."** Say whether a partial or positive finding counts (D13). Say whether a finding reported second-hand from a companion disposition counts (D04). Say whether the motion-to-reopen "inherently unbelievable" standard counts (D46).
4. **PSG.** Specify:
   - whether family association with a politically active relative counts as a family PSG, as imputed political opinion, or both (D09, D43, D52);
   - whether a CAT-only claim can be "based on" a PSG (D49);
   - whether a PSG argument that was raised and later waived counts (D16);
   - whether the words "particular social group" must appear (D38 uses "protected group (i.e., the family unit)").
5. **Death threats.** Say whether an *explicit* threat to kill is required, or whether implied lethal threats count (a gun displayed, "come back for real", "We'll find you"). See D05, D18, D42.
6. **Physical violence.** Say whether attempted violence counts, such as an attempted abduction with no described contact (D53). Say whether allegations accepted as true at the pleading stage count as "the record describes" (D19).
7. **Non-government actor.** Specify how to classify state-aligned irregular forces, such as Nicaraguan parapolice and paramilitaries (D51), ruling-party members backed by police hostility (D08), and assailants who are not identified (D44).
8. **Nexus.** Confirm that only an affirmative IJ or BIA finding counts. That excludes a court's own view (D07, D41, D50), a concurrence (D15), and a negative agency finding (D15, D41). Say whether a grant of withholding or asylum "on account of" a ground counts (D17). State that CAT-only cases are `false` (D47).
9. **One-year bar.** Say whether "the opinion notes that the petitioner missed" the deadline is satisfied when the opinion only says the bar was argued and not reached (D40). Remind labelers that the 90-day motion-to-reopen and 30-day petition-for-review deadlines are different deadlines (D06, D54).

### Human labels that should be corrected (18)

| ID | Case | Feature | From → To |
|---|---|---|---|
| D04 | 23-3858-2025-04-23 | credibility_finding | false → true |
| D07 | 20-72806-2023-01-12 | nexus_requirement_met | true → false |
| D08 | 20-72806-2023-01-12 | persecutor_nongovernmental_actor | false → true |
| D12 | 15-71553-2021-12-14 | asylum_requested | false → true |
| D14 | 15-71553-2021-12-14 | protected_ground_political_opinion | true → false |
| D17 | 24-631-2025-08-27 | nexus_requirement_met | false → true |
| D18 | 24-631-2025-08-27 | past_persecution_death_threats | true → false |
| D19 | 24-631-2025-08-27 | past_persecution_physical_violence | false → true |
| D37 | 20-70397-2022-08-12 | persecutor_nongovernmental_actor | false → true |
| D38 | 20-70397-2022-08-12 | protected_ground_particular_social_group | false → true |
| D40 | 22-761-2023-04-20 | bars_one_year_deadline_missed | true → false |
| D41 | 14-70905-2020-01-28 | nexus_requirement_met | true → false |
| D42 | 14-70905-2020-01-28 | past_persecution_death_threats | true → false |
| D43 | 14-70905-2020-01-28 | protected_ground_particular_social_group | true → false |
| D47 | 18-70084-2020-07-17 | nexus_requirement_met | true → false |
| D50 | 24-2787-2025-05-16 | nexus_requirement_met | true → false |
| D52 | 24-2787-2025-05-16 | protected_ground_particular_social_group | true → false |
| D53 | 20-71340-2021-05-10 | past_persecution_physical_violence | true → false |

D18 and D42 (death threats) and D53 (attempted abduction) have the lowest confidence of these, 62–65. If the codebook is amended to count implied lethal threats or attempted violence, they would flip back.

**Hold for re-adjudication after the codebook is fixed (unclear; the human value is not demonstrably wrong):**

| ID | Feature | Human value | What decides it |
|---|---|---|---|
| D09 | PSG | true | family association vs. imputed political opinion |
| D10 | asylum_requested | true | inference from a rehearing order; leans true |
| D11 | withholding_requested | true | inference from a rehearing order; leans true |
| D44 | non-government actor | true | the assailant is never identified |
| D46 | credibility_finding | false | whether "inherently unbelievable" counts |
| D49 | PSG | true | whether a CAT-only claim can be based on a PSG |
| D51 | non-government actor | false | how to classify state-aligned paramilitaries |

### Which advocate was most persuasive

- **Overall**, the **mistral** brief was the most reliable: its confidence ordering tracked my rulings closely. The **human** brief was the most candid, assigning confidence ≤15 to nearly every item the human lost.
- **On the organizational cases**, the human brief was decisive, and the llama advocate conceded every one.
- **The advocates' own stated weaknesses were frequently decisive.** Examples from the human brief: D04 ("I am stretching here"), D07, D12, D14, D17, D19, D37, D38, D41, D47, D50 and D52. Examples from the llama brief: D01–D03, D06, D15, and D21–D36.
- **Advocate confidence was a good predictor of the outcome.** Every item where any advocate's confidence was ≥85 was resolved in that party's favor, without exception.

## 2. Per-item rulings

Legend: H / L / M are the human, llama and mistral values. "Bad evidence" names the party that had the correct value but cited unsupportive or fabricated evidence.

### D01 — 21-70493-2022-09-14 — CAT_requested

H=true, L=false, M=false → **correct: true** | Verdict: **human** | Confidence: 95

Footnote 1 (l.236-238, 268-271) reports the BIA's "prior determination that [Hernandez] did not meet his burden of proving eligibility on the merits of his applications" for withholding of removal or CAT protection; an application adjudicated on the merits was sought, even though it is "not at issue here." Human brief most persuasive; both LLM advocates conceded (conf. 3 and 8).

### D02 — 21-70493-2022-09-14 — asylum_requested

H=true, L=false, M=true → **correct: true** | Verdict: **human** | Confidence: 98

l.156: "The BIA also denied Hernandez's application for asylum"; l.221-222: he "sought cancellation of removal ... and asylum." Llama's "Not mentioned" is false; its own advocate conceded (conf. 3).

### D03 — 21-70493-2022-09-14 — withholding_requested

H=true, L=false, M=false → **correct: true** | Verdict: **human** | Confidence: 93

Same footnote 1 (l.236-238, 268-269): "his applications" for withholding of removal were decided on the merits, so withholding was sought. Human brief most persuasive; both LLM advocates conceded.

### D04 — 23-3858-2025-04-23 — credibility_finding

H=false, L=true, M=true → **correct: true** | Verdict: **llm (llama;mistral)** | Confidence: 88

Footnote 5 (l.363-364): "As discussed in the concurrently filed memorandum disposition, the IJ found Oscar to be not credible." The codebook asks only whether the IJ or BIA made an explicit finding, not whether this opinion relies on it. Mistral/llama briefs persuasive; the human advocate's own weakness ("I am stretching here") was decisive.

### D05 — 23-3858-2025-04-23 — past_persecution_death_threats

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 62

The 2014 attackers left "threatening to come back 'for real'" (l.347-348) and the 2021 remark was "we never give up. We [are] going to meet again" (l.393-394); neither is a threat to kill, and no death language appears. Human brief more persuasive; llama advocate's own weakness (no mention of death or killing) was decisive. Coded consistently with D18 and D42.

### D06 — 16-72752-2022-04-26 — bars_one_year_deadline_missed

H=false, L=true, M=true → **correct: false** | Verdict: **human** | Confidence: 95

The only deadline is the 90-day motion-to-reopen deadline (l.236, 250-251: "two exceptions to the 90-day deadline"); the opinion never mentions the one-year asylum bar or 1158(a)(2)(B). Both LLMs confused deadlines; their advocates conceded (conf. 3-4).

### D07 — 20-72806-2023-01-12 — nexus_requirement_met

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 93 | Bad evidence: **llama**

"neither the IJ nor the BIA proceeded to analyze whether Singh had established the other elements" (l.269-272) and protected grounds "still needs to be addressed on remand" (l.904-912); the human's quote (l.~747-750) is the court's severity analysis. Mistral brief most persuasive; human advocate conceded (conf. 8). Llama's evidence is about the unable-or-unwilling prong (l.898-903), not nexus.

### D08 — 20-72806-2023-01-12 — persecutor_nongovernmental_actor

H=false, L=true, M=true → **correct: true** | Verdict: **llm (llama;mistral)** | Confidence: 80 | Bad evidence: **mistral**

Persecutors are "members of the Congress Party" (l.305-334); the IJ said future harm "would be at the hands of private individuals" (l.~422-424) and the BIA found no evidence they "were public officials" (l.466-470); remand is on unable-or-unwilling (l.896-903). Mistral brief persuasive on the merits, but mistral's own quote (father in India, country reports, l.~454-462) does not identify any persecutor.

### D09 — 20-72806-2023-01-12 — protected_ground_particular_social_group

H=true, L=false, M=false → **correct: unclear** | Verdict: **unclear** | Confidence: 50

Singh's claim is "due to his familial association with his brother, who is a member of the ... Mann Party, and his own affiliation" (l.259-262; again at l.908-910); family association could be a family PSG or the classic route to imputed political opinion, and no PSG is ever named. Human (55) and mistral (45) advocates both acknowledge the ambiguity; the text does not settle it.

### D10 — 19-70961-2023-08-15 — asylum_requested

H=true, L=false, M=false → **correct: unclear** | Verdict: **unclear** | Confidence: 55

The order never states what relief Salguero Sosa sought; petitioner-specific text refers only to "past persecution" and "relief" (l.165-170, 370-375), while asylum and withholding appear only as general law (l.53, 190-196). The inference that asylum and/or withholding was sought is strong but the text does not say which; human brief is the strongest if inference is allowed.

### D11 — 19-70961-2023-08-15 — withholding_requested

H=true, L=true, M=false → **correct: unclear** | Verdict: **unclear** | Confidence: 55

As in D10: withholding appears only in generic references to "the asylum and withholding regulations" (l.53, 134, 190-205), and llama's quoted summary (l.~42-47) does not mention withholding at all. Strong inference, but no petitioner-specific statement.

### D12 — 15-71553-2021-12-14 — asylum_requested

H=false, L=true, M=false → **correct: true** | Verdict: **llm (llama)** | Confidence: 95

l.295-297: "Alcaraz conceded inadmissibility, but applied for asylum, withholding of removal, and protection under CAT"; not appealing the asylum bar (l.311-315) does not undo the application. Llama brief persuasive; the human advocate conceded (conf. 5). Mistral agreed with the human and is also wrong.

### D13 — 15-71553-2021-12-14 — credibility_finding

H=true, L=false, M=false → **correct: true** | Verdict: **human** | Confidence: 70

The IJ found Alcaraz "credible as far as testifying to the harm he suffered while in the custody of the [Mexican] police" (l.336-338), an explicit (partial, positive) credibility finding; the LLMs answered the narrower question of whether there was an adverse finding (l.297-298). Human brief most persuasive; both LLM advocates conceded (15, 20).

### D14 — 15-71553-2021-12-14 — protected_ground_political_opinion

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 95

No political content: the beating followed a fight with his neighbor (l.270-278) and is called "police brutality"/"police mistreatment" (l.628-630); the word "political" never appears. Human advocate conceded (conf. 3).

### D15 — 23-4420-2026-01-20 — nexus_requirement_met

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 92

"the IJ concluded that Guevara-Serrano's religion was neither 'one central reason' nor 'a reason'" (l.400-402); the concurrence's view that nexus is satisfied (l.474-476) is a judge's, not the IJ's or BIA's. Human brief most persuasive; llama advocate conceded (conf. 5).

### D16 — 23-4420-2026-01-20 — protected_ground_particular_social_group

H=true, L=false, M=false → **correct: true** | Verdict: **human** | Confidence: 60 | Bad evidence: **human**

The BIA noted that her "CAT, political opinion, and particular social group arguments were waived" (l.419-422), so a PSG theory was presented and analyzed by the IJ; the codebook does not exclude waived theories. Human's value is right but its evidence (the religion quote, l.~466-472) supports religion, not PSG; the human advocate flagged this.

### D17 — 24-631-2025-08-27 — nexus_requirement_met

H=false, L=false, M=true → **correct: true** | Verdict: **llm (mistral)** | Confidence: 85

"The IJ found that Ibarra-Perez had suffered past persecution in Cuba on account of his political opinion and granted him withholding" (l.232-234), and later granted asylum on that basis (l.357-359); that is an IJ nexus finding. Mistral brief persuasive; human advocate conceded (conf. 15). Llama agreed with the human and is also wrong.

### D18 — 24-631-2025-08-27 — past_persecution_death_threats

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 62

The men showed a gun, forced him into a truck, demanded he be a drug mule or pay, and said "We'll find you" (l.318-326); that is coercive but not a threat to kill, and "end up dead" (l.329-330) is other immigrants' advice. Llama brief (60) most persuasive; human advocate's weakness (no speaker threatens to kill) decisive. Coded consistently with D05 and D42.

### D19 — 24-631-2025-08-27 — past_persecution_physical_violence

H=false, L=true, M=true → **correct: true** | Verdict: **llm (llama;mistral)** | Confidence: 90

"Ibarra-Perez fled Cuba after two decades of beatings, surveillance, threats, and harassment" (l.191-192); the dissent's "at no point ... physically harmed" (l.2068-2069) concerns Mexico. Mistral/llama briefs persuasive; human advocate conceded (conf. 12).

### D20 — 24-631-2025-08-27 — persecutor_nongovernmental_actor

H=true, L=true, M=false → **correct: true** | Verdict: **human** | Confidence: 88 | Bad evidence: **llama**

Three men with a gun demanded he be a drug mule (l.316-325); others told him to work for "the criminal groups" (l.329-330); the summary says he was "recruited and threatened by gang members" (l.53, 160). Human brief persuasive. Llama's quote (extortion by "Mexican police officers and other authorities", l.195-197) describes government actors and does not support the label.

### D21 — 19-16487-2020-07-06 — asylum_requested

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 95

Plaintiffs are four nonprofit organizations (caption l.5-12; l.350) suing over a Rule; no petitioner or asylum application exists. Llama's quote (l.929) describes the Rule. Human brief persuasive; llama advocate conceded (15).

### D22 — 19-16487-2020-07-06 — protected_ground_particular_social_group

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 96

Llama's only basis is the treaty definition of "refugee" (l.422-427), which is general law, not a claim; no individual claim exists in this organizational suit. Llama advocate conceded (5).

### D23 — 19-16487-2020-07-06 — protected_ground_political_opinion

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 96

Same generic refugee definition (l.422-427); no claim based on political opinion. Llama advocate conceded (5).

### D24 — 18-17274-2021-03-24 — CAT_requested

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 97

Organizational APA challenge (l.102-104). Llama's "evidence" ("The Organizations sought protection under the Convention Against Torture...") does not appear in the text; it is the codebook definition with the subject swapped. Llama advocate conceded (8).

### D25 — 18-17274-2021-03-24 — asylum_requested

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 96

Llama's quote (l.827-830) concerns the precedential effect of the motions-panel order, not any asylum application; no petitioner exists. Llama advocate conceded (15).

### D26 — 18-17274-2021-03-24 — credibility_finding

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 98

No IJ or BIA proceeding is under review; llama's evidence is the codebook definition copied verbatim, and "credible" appears only as the credible-fear standard. Llama advocate conceded (2).

### D27 — 18-17274-2021-03-24 — nexus_requirement_met

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 98

No agency nexus determination exists; llama's evidence is the codebook definition verbatim. Llama advocate conceded (2).

### D28 — 18-17274-2021-03-24 — persecutor_nongovernmental_actor

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 97

No individual persecution is described; llama's evidence is the codebook definition verbatim. Llama advocate conceded (5).

### D29 — 18-17274-2021-03-24 — protected_ground_particular_social_group

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 97

PSG appears only in the statutory definition (l.1734) and a footnote about another case (l.1332); llama's evidence is the codebook definition. Llama advocate conceded (4).

### D30 — 18-17274-2021-03-24 — protected_ground_political_opinion

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 97

Political opinion appears only in the statutory definition (l.1734); llama's evidence is the codebook definition. Llama advocate conceded (4).

### D31 — 18-17274-2021-03-24 — withholding_requested

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 97

Withholding is discussed only as general law and as the clients' workload (l.~1101-1107, 2206); llama's evidence ("The Organizations sought withholding...") is a rewritten codebook definition, not opinion text. Llama advocate conceded (8).

### D32 — 18-17274-2020-02-28 — CAT_requested

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 95

Llama's quote (l.2050-2052: "For migrants affected by the Rule, withholding of removal and CAT protection are the only forms of relief available") is public-interest analysis about migrants generally, not a request by a petitioner. Llama advocate conceded (8).

### D33 — 18-17274-2020-02-28 — asylum_requested

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 96

Llama's quote (l.472-475) is the Organizations' APA notice-and-comment argument; no asylum application by any petitioner. Llama advocate conceded (15).

### D34 — 18-17274-2020-02-28 — protected_ground_particular_social_group

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 96

Llama's quote is the statutory/treaty refugee definition (l.1593-1596), not anyone's claim. Llama advocate conceded (5).

### D35 — 18-17274-2020-02-28 — protected_ground_political_opinion

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 96

Same generic refugee definition (l.1593-1596). Llama advocate conceded (5).

### D36 — 18-17274-2020-02-28 — withholding_requested

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 96

Llama's quote (l.476-480) is an arbitrary-and-capricious argument and does not mention withholding at all. Llama advocate conceded (8).

### D37 — 20-70397-2022-08-12 — persecutor_nongovernmental_actor

H=false, L=true, M=true → **correct: true** | Verdict: **llm (llama;mistral)** | Confidence: 88

She claims persecution by "her brother's former bosses ... threatening to kill her" (l.156-160), and the IJ found she "fears crime in general" (l.196); nothing suggests state actors, and the codebook covers claimed and feared persecution. LLM briefs persuasive; human advocate conceded (8).

### D38 — 20-70397-2022-08-12 — protected_ground_particular_social_group

H=false, L=true, M=true → **correct: true** | Verdict: **llm (llama;mistral)** | Confidence: 93

"The IJ found that Ramirez-Cordova failed to establish a nexus between the harm she fears and her membership in a protected group (i.e., the family unit)" (l.192-198); the claim is based on a family PSG even though it failed. The human's own evidence quotes this line; the human advocate conceded (5).

### D39 — 24-5221-2026-05-04 — past_persecution_physical_violence

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 82

The only violence mentioned is "an attack on his family in Lagos" (l.76, 89); nothing says Otuya himself was harmed, and the codebook requires violence inflicted on the petitioner. Human brief persuasive; llama advocate conceded (15).

### D40 — 22-761-2023-04-20 — bars_one_year_deadline_missed

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 80

Footnote 2 (l.134-136): "we need not reach the parties' arguments concerning the one-year bar to asylum"; the opinion never says he missed it. The human's evidence (l.101-103) is the 1003.2(c)(1) requirement to attach an application, and the human's note says "Assumed." Mistral/llama briefs persuasive; the human advocate's weakness was decisive.

### D41 — 14-70905-2020-01-28 — nexus_requirement_met

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 93 | Bad evidence: **llama**

The IJ held that "even if credible, Margosyan's asylum and withholding of removal claims failed because she failed to show past or future persecution on account of a protected ground" (l.56-60); the court's contrary, conditional view (l.186-190) is not an agency finding. Mistral brief most persuasive; llama's "Not mentioned" is inaccurate (nexus is discussed at length).

### D42 — 14-70905-2020-01-28 — past_persecution_death_threats

H=true, L=false, M=true → **correct: false** | Verdict: **llm (llama)** | Confidence: 65

Authorities targeted her "by threatening her, intervening in her employment, raping her, and arresting her" (l.174-178); the content of the threats is unspecified, and the killings (l.170-172) concern her husband's party colleagues. Llama brief most persuasive; human advocate conceded (30). Mistral agreed with the human and is also wrong.

### D43 — 14-70905-2020-01-28 — protected_ground_particular_social_group

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 82

The opinion treats her relationship to her husband only as a route to "an imputed political opinion" (l.140-150, 186-190); "particular social group" appears only in the statutory list (l.136-138). Human's own evidence is about political opinion; human advocate conceded (12).

### D44 — 22-629-2024-02-20 — persecutor_nongovernmental_actor

H=true, L=false, M=true → **correct: unclear** | Verdict: **unclear** | Confidence: 50

He "was assaulted in Mexico when he was eleven years old because he was gay" (l.72-74), with no assailant identified; future exposure runs through "government officials and medical personnel" and "strangers" (l.85-89). Private actors are a plausible inference but the text does not indicate it. The human's note ("persecuted by family member") has no support in the text.

### D45 — 17-71346-2020-06-17 — past_persecution_physical_violence

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 88

The notes, calls, and the uncle's murder were "directed at Cruz-Ramirez's family" (l.67-71) and the shooting was "at his friend's house" (l.85-87); no violence to the petitioner is described. Human brief persuasive; llama advocate conceded (10).

### D46 — 18-70505-2020-12-07 — credibility_finding

H=false, L=true, M=true → **correct: unclear** | Verdict: **unclear** | Confidence: 50

The agency found "Li's second affidavit was 'inherently unbelievable'" (l.98-100), the motion-to-reopen standard, and the court invokes adverse-credibility law only by analogy ("Cf.", fn.3 l.120-124). Whether that counts as an "explicit credibility finding" depends on a definition the codebook does not supply; all three advocates put it in the 40-70 range.

### D47 — 18-70084-2020-07-17 — nexus_requirement_met

H=true, L=true, M=false → **correct: false** | Verdict: **llm (mistral)** | Confidence: 93

CAT-only petition (l.44-52) with no nexus, "on account of," or "central reason" language; the BIA "appeared to agree" only that he would likely suffer severe harm (l.100-102). Mistral brief most persuasive; human advocate conceded (10). Llama agreed with the human and is also wrong.

### D48 — 18-70084-2020-07-17 — past_persecution_physical_violence

H=false, L=true, M=true → **correct: false** | Verdict: **human** | Confidence: 92

"As many as seven members of his family in Honduras have suffered gang attacks, including rape, brutal beatings and shootings" (l.88-92); no past violence against Coto Ortiz himself is described. Human brief persuasive; both LLM advocates conceded (7-8).

### D49 — 18-70084-2020-07-17 — protected_ground_particular_social_group

H=true, L=false, M=true → **correct: unclear** | Verdict: **unclear** | Confidence: 50

"Because of his family membership, he would be a target for gangs" (l.86-88), but this is a CAT-only claim (l.44-48), which has no protected-ground element. Whether a CAT claim can be "based on" PSG membership is a codebook gap; the human (50) and llama (62) advocates both acknowledge this.

### D50 — 24-2787-2025-05-16 — nexus_requirement_met

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 92 | Bad evidence: **llama**

"We leave the remaining elements of past persecution (that 'the persecution was on account of one or more protected grounds' ...) to be addressed on remand" (l.185-191); the IJ denied relief and made no nexus finding. Mistral brief most persuasive; human advocate conceded (12). Llama's "Not mentioned" is inaccurate, since nexus is expressly reserved.

### D51 — 24-2787-2025-05-16 — persecutor_nongovernmental_actor

H=false, L=true, M=true → **correct: unclear** | Verdict: **unclear** | Confidence: 50

The assailants are "parapolice" and "paramilitary officers" (l.74-76, 99) who acted expressly for the regime ("for not supporting the Nicaraguan government", l.101-103); the IJ grouped them with police (l.236-239), and the court left open whether the persecution was by the government or by forces it could not control (l.189-191). The codebook does not say how to classify state-aligned irregular forces.

### D52 — 24-2787-2025-05-16 — protected_ground_particular_social_group

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 80

Every stated motive is political (l.68-74, 89-91, 101-103); the threat to "[Alba's father] and his family" (l.267-269) names a target, not a protected ground, and "particular social group" never appears. Mistral/llama briefs persuasive; human advocate conceded (12).

### D53 — 20-71340-2021-05-10 — past_persecution_physical_violence

H=true, L=false, M=false → **correct: false** | Verdict: **llm (llama;mistral)** | Confidence: 62

The only past harm described is "the death threats and attempted abduction Avila-Arias suffered" (l.69-70), with no force, contact, or injury described; the codebook examples are inflicted harm. The human's quote supports death threats, not physical violence. Mistral brief (72) most persuasive.

### D54 — 19-71833-2021-03-23 — bars_one_year_deadline_missed

H=false, L=true, M=false → **correct: false** | Verdict: **human** | Confidence: 97

The only deadline is the 30-day petition-for-review deadline (l.51-57); asylum timing and the one-year bar are never mentioned. Llama confused deadlines; its advocate conceded (2).

