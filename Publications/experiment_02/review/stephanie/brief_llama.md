# Advocate brief: `meta/llama-3.3-70b-instruct` (llama) is correct

Scope: the 50 items in `method_a_items.json` where `disagreeing_models` contains `"llama"` (D11, D17, D20 and D47 are skipped). Line numbers are approximate and refer to `text/<case_id>.txt` (pdftotext -layout). Every quotation was checked against the opinion text. Where llama's own evidence string is not in the opinion, or does not support its answer, I say so.

General note on the advocacy. The codebook defines most features in terms of "the petitioner" and what "the IJ or BIA" did. Two recurring patterns explain most of llama's disagreements:
(a) In three organizational APA suits (East Bay Sanctuary Covenant, 19-16487 and both 18-17274 opinions), llama marked a long list of features `true`. Most of those `true` answers are hard to defend. In several cases llama's "evidence" just restates the codebook definition.
(b) In ordinary petitions for review, llama's `false` answers based on "Not mentioned" are sometimes right in value even though the "not mentioned" rationale is literally wrong. For example, nexus is discussed, but the agency did not find it met.

Summary table of confidences is at the end.

---

## D01 — 21-70493-2022-09-14 — CAT_requested

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The opinion's holdings concern only LPR cancellation and asylum: "(1) under our precedent, his TPS does constitute an admission ... and (2) the BIA applied an improper legal standard in deciding that his 2016 conviction was for a particularly serious crime" (l.159-164). The procedural history describes what Hernandez sought in the relevant proceeding: he "sought cancellation of removal under 8 U.S.C. § 1229b(a) (LPR cancellation) and asylum" (l.221-223). CAT is never raised as a live claim before the court. The only reference is in footnote 1, which says CAT eligibility "is not at issue here" (l.270-271). A labeler reading the operative opinion could reasonably conclude that CAT was not a claim before the court.

**Weaknesses.** This position is very weak. Footnote 1 (l.237-240, 268-271) quotes the BIA's "prior determination that [Hernandez] did not meet his burden of proving eligibility on the merits of his applications' for withholding of removal or CAT protection." That says plainly that he filed an application for CAT protection, and the codebook asks whether he "sought" it, not whether it is at issue on review. Llama's evidence, "Not mentioned in the opinion," is factually false: CAT is mentioned.

**Confidence.** 3

## D02 — 21-70493-2022-09-14 — asylum_requested

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** None that survives the text. The only arguable hook is that the asylum denial rests on a statutory bar (particularly serious crime), not on the merits. But the codebook asks only whether the petitioner applied for asylum.

**Weaknesses.** The text contradicts llama directly: "The BIA also denied Hernandez's application for asylum concluding that his 2016 domestic-violence conviction was a 'particularly serious crime'" (l.156-158), and "Hernandez conceded removability and sought cancellation of removal ... and asylum" (l.221-223). An entire section is headed "B. Asylum" (l.604). Llama's "Not mentioned" is false.

**Confidence.** 3

## D03 — 21-70493-2022-09-14 — withholding_requested

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** Withholding appears only in footnote 1, which disclaims it: "Accordingly, Hernandez's eligibility for those forms of relief is not at issue here" (l.270-271). The body of the opinion lists only cancellation and asylum as the relief sought (l.221-223).

**Weaknesses.** Footnote 1 reports the BIA's determination that he "did not meet his burden of proving eligibility on the merits of his applications' for withholding of removal or CAT protection" (l.238-240, 268-269). He therefore applied for withholding. "Not at issue here" is not the same thing as "not sought," and the codebook asks about seeking. The human's quotation is accurate.

**Confidence.** 3

## D04 — 23-3858-2025-04-23 — credibility_finding

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Footnote 5 states verbatim: "As discussed in the concurrently filed memorandum disposition, the IJ found Oscar to be not credible. For ease of analysis, however, the version of the facts presented in this section is taken from his testimony." (l.362-365). That is an explicit statement that the IJ made a credibility finding about the petitioner. The codebook asks only whether "the IJ or BIA made an explicit credibility finding about the petitioner." It does not require the published opinion to rely on that finding. The opinion also says the IJ "denied it on multiple alternative grounds" and that the BIA upheld "the IJ's other determinations" (l.410-420). Those other grounds are consistent with the adverse credibility finding having been part of the agency decision. Llama's evidence ("The IJ found Oscar to be not credible.") is a verbatim excerpt.

**Weaknesses.** The finding appears only in a footnote, and the court sets it aside "for ease of analysis." The published opinion decides the case solely on the firm-resettlement bar. A labeler who codes only what the opinion itself analyzes might say no credibility finding is at issue. The opinion does not say whether the BIA affirmed the credibility finding. Still, the codebook says "IJ or BIA," so the IJ's finding is enough. The human gave no evidence or notes, which suggests the footnote was overlooked rather than rejected after consideration.

**Confidence.** 85

## D05 — 23-3858-2025-04-23 — past_persecution_death_threats

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The PHTK men "punched and kicked Oscar, pushed his then-girlfriend ... and left only when they heard the sound of a gunshot nearby, threatening to come back 'for real.'" (l.345-348). In context the threat came right after an armed-gang beating and in the presence of gunfire, so "for real" most naturally means coming back to finish the job, which is a threat to kill. Later one of the 2014 attackers told him in Chile, "[W]e never give up. We [are] going to meet again." (l.393-394), which repeats a continuing threat to his life. Oscar described the PHTK as "a violent gang" (l.338). Llama's quote ("threatening to come back 'for real'") appears in the text.

**Weaknesses.** Neither statement mentions death or killing, and no "death threat" appears anywhere in the opinion. "Come back for real" could mean a more serious beating. The codebook says "death threats," and reading lethality into an ambiguous threat is a stretch. The IJ also found Oscar not credible (fn.5), although the codebook asks only whether the record "describes" the threats. If a coder requires an explicit threat to kill, the human is right.

**Confidence.** 40

## D06 — 16-72752-2022-04-26 — bars_one_year_deadline_missed

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Petitioner entered in 1987 and again in February 1997 (l.128-146). He first sought asylum in a July 10, 2013 motion to reopen (l.178-182), more than sixteen years after his last entry. By the plain arithmetic of the record, any asylum application was filed long after the one-year window. The opinion repeatedly calls the filing "untimely by over sixteen years" (l.193-194, 249-250).

**Weaknesses.** This is fatal. The deadline the opinion discusses is the 90-day motion-to-reopen deadline: "the motion must be filed within 90 days of the removal order. Id. §§ 1229a(c)(7)(A), (C)" (l.235-237), and "two exceptions to the 90-day deadline excuse the delay" (l.250-251). The opinion never mentions the one-year asylum deadline or § 1158(a)(2)(B). The codebook requires that "the opinion notes" a missed one-year deadline, and inferring one from dates is not "noting." Llama's quote is accurate (l.193-196), but it concerns the wrong deadline.

**Confidence.** 3

## D07 — 20-72806-2023-01-12 — nexus_requirement_met

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The codebook asks whether the IJ or BIA found that nexus was established. Neither did. The opinion says: "After reaching this conclusion, neither the IJ nor the BIA proceeded to analyze whether Singh had established the other elements of an asylum claim based on past persecution." (l.270-273). Under "iii. Protected grounds": "Singh argues that he was attacked for his own attributed political opinion and his association with his brother ... As above, we clarify that this question still needs to be addressed on remand." (l.904-912). The summary agrees that the BIA had not resolved "whether the persecution was on account of a statutorily protected ground" (l.117-121). The human's evidence ("The attacks against Singh were connected with particular threats," l.748-749) comes from the court's severity analysis, where it distinguishes Hoxha, not from a nexus finding. It is also the Ninth Circuit's reasoning, not the IJ's or BIA's.

**Weaknesses.** Llama's evidence string is a near-quote about the government-control prong ("the BIA did not address the question of whether the government was either 'unable or unwilling to control' the attackers ... this prong ... has not yet been resolved," l.898-903), not about nexus. So llama reached the right answer while citing the wrong passage. The facts (attackers demanding he quit the Mann Party) strongly suggest nexus would be found on remand, but that is not an IJ/BIA finding.

**Confidence.** 92

## D08 — 20-72806-2023-01-12 — persecutor_nongovernmental_actor

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The attackers were members of a political party, not state agents: "members of the Congress Party had verbally and physically attacked him" (l.305-311). "Singh knew that they were from the Congress Party because they said that Singh needed to join 'our party, the Congress Party'" (l.331-333). The agency found that the persecutors were not government: the IJ found "Singh did not establish that his persecutors were members of the Indian government or a government-sponsored entity" (l.402-404), and the BIA relied on "the record lacks evidence to show that the 'unknown, masked individuals' who confronted [Singh] were public officials or were doing so on behalf of the Indian government" (l.468-472). The IJ said "[a]ny fear of future harm in India possessed by [Singh] would be at the hands of private individuals" (l.421-423). The court frames the remaining question as whether the government was "unable or unwilling to control" the attackers (l.889-903), which is the test that applies to non-government persecutors.

**Weaknesses.** Llama's evidence, "The attackers were members of the Congress Party, a non-governmental entity," is a paraphrase and is not verbatim. The police told Singh he was filing "a false report against the government that was currently in power" (l.343-344), which links the Congress Party attackers to the ruling government. A labeler might treat attacks by ruling-party operatives, backed by police threats to "frame you in a false case" (l.355-358), as government persecution. The police threats are themselves state conduct. The court did not resolve the source-of-persecution prong.

**Confidence.** 78

## D09 — 20-72806-2023-01-12 — protected_ground_particular_social_group

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The opinion never frames Singh's claim as a particular social group claim. The only uses of "particular social group" are generic recitations of the refugee definition (l.539-540; dissent l.1196). When the court states Singh's theory of nexus, it is political: "Singh argues that he was attacked for his own attributed political opinion and his association with his brother, a member of the Mann Party" (l.908-910). Read that way, the brother association is the source of an imputed political opinion, the same structure as the "association with ... people who are known to hold a particular political opinion" doctrine. Every account of the attacks ties them to party affiliation: "because of his affiliation with the Mann Party" (l.310-311), and demands to "quit the Mann Party and join the Congress Party" (l.327-328). No family-based PSG is defined, named, or analyzed.

**Weaknesses.** The opening paragraph says he fears persecution "due to his familial association with his brother ... and his own affiliation with that Party" (l.259-262). It lists familial association separately from party affiliation, and in Ninth Circuit practice family is the paradigmatic PSG. A coder reading "familial association" as a family PSG claim has a reasonable basis. Llama's "Not mentioned in the opinion" is too strong, since "particular social group" does appear, though only generically.

**Confidence.** 35

## D10 — 19-70961-2023-08-15 — asylum_requested

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** This document is an order denying rehearing en banc, with a concurrence and a dissent. It never states that Salguero Sosa applied for asylum. Both of the human's quotations are generic statements of law: "interpretation of the asylum and withholding regulations has been a part of Ninth Circuit and BIA precedent" (l.52-55, 189-192), and "When evaluating applications for asylum and withholding of removal, IJs and the BIA determine whether individual applicants have met statutory criteria" (l.193-195). Neither says anything about this petitioner's application. The petitioner-specific passages refer only to "past persecution" and "relief": "Salguero Sosa contended that the IJ erred in interpreting 'past persecution' ... the agency was mistaken in what it required him to show to earn relief" (l.369-375). A coder who requires a statement that the petitioner applied for asylum finds none.

**Weaknesses.** The inference is strong. A past-persecution claim is by definition an asylum or withholding claim, and the dissent begins "We ... review a denial of asylum based on a failure to show past persecution" (l.862-863) while discussing this case. The underlying panel opinion (55 F.4th 1213) was an asylum and withholding case. A reasonable coder would infer that asylum was requested, and the codebook does not say "explicitly." Llama's "Not mentioned" is literally wrong, since asylum is mentioned many times.

**Confidence.** 25

## D12 — 15-71553-2021-12-14 — asylum_requested

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote is verbatim: "Alcaraz conceded inadmissibility, but applied for asylum, withholding of removal, and protection under CAT." (l.294-297). The IJ then held that his aggravated felony conviction made "him ineligible for asylum. Alcaraz does not appeal that finding." (l.311-315). The codebook asks whether the petitioner applied for asylum, and he did. The human probably coded `false` because the petition for review covers only withholding and CAT (l.192-194). That conflates the claims on review with the relief requested.

**Weaknesses.** The opening paragraph describes the BIA order as denying "his applications for withholding of removal and deferral of removal under the Convention Against Torture" (l.191-194), and asylum is not before the court. If the codebook is read as "claims at issue in this opinion," the human's coding has some logic. The codebook's text ("applied for asylum") does not support that reading.

**Confidence.** 93

## D13 — 15-71553-2021-12-14 — credibility_finding

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The opinion's central point is that the IJ made no explicit credibility finding: "Alcaraz testified before the IJ, who did not make an adverse credibility determination" (l.297-298). The prior panel faulted the BIA for crediting the probation report "without making an explicit adverse credibility finding as to Alcaraz" (l.382-385). The court treats the case as one governed by the rule for when "the IJ did not make an explicit adverse credibility determination" (l.578-586). The court also remands so that cross-examination "could affect both the IJ's credibility determination as to Alcaraz" (l.608-610), which implies that no complete credibility determination exists yet. On this reading, the CAT-only remark that he was "credible as far as testifying to the harm he suffered while in the custody of the [Mexican] police" (l.336-338) is a narrow statement about one topic, not a credibility finding about the petitioner.

**Weaknesses.** The codebook says "an explicit credibility finding," not "an adverse" one. The IJ's statement that Alcaraz was "credible as far as testifying to the harm he suffered" is an explicit, if limited, positive credibility finding about the petitioner, and the human's quotation is accurate. Llama's evidence ("did not make an adverse credibility determination") answers a narrower question than the codebook asks. Most coders would mark this `true`.

**Confidence.** 15

## D14 — 15-71553-2021-12-14 — protected_ground_political_opinion

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The word "political" does not appear anywhere in this opinion. The only harm described is a police beating after a fight with a neighbor: "upon his release from jail, he returned to his apartment where he had just fought with his neighbor ... Alcaraz claims that five policemen beat him 'all over' with '[t]heir clubs'" (l.270-276). The court calls it "police brutality" and "police mistreatment" (l.625-630). Nothing ties the beating to an actual or imputed political opinion. The court also expressly declines to address "the merits of Alcaraz's persecution claim" (l.552-553). The human's evidence ("Police mistreatment pg. 18") identifies a harm, not a protected ground. Police mistreatment alone is not political-opinion persecution.

**Weaknesses.** The opinion never states what protected ground his withholding claim rested on, so a political-opinion theory below cannot be ruled out. It is simply absent from the text. Llama's "Not mentioned" is accurate here.

**Confidence.** 92

## D15 — 23-4420-2026-01-20 — nexus_requirement_met

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The best argument is that the record, as described by the concurrence, establishes nexus: the IJ found Guevara-Serrano's testimony credible, and she testified that Oscar beat her "because [she] was going to church" (l.466-473). The concurrence would hold "the nexus element of the withholding claim must be considered satisfied on remand" (l.474-476). Llama's evidence is a near-verbatim quote of the concurrence (l.464-466).

**Weaknesses.** This position is not defensible under the codebook. The codebook asks whether "the IJ or BIA found that the petitioner established the required nexus." The IJ found the opposite: "the IJ concluded that Guevara-Serrano's religion was neither 'one central reason' nor 'a reason' for Oscar's persecution of her" (l.400-402). The concurrence reads the BIA as having adopted that negative conclusion (l.402-409). The majority remands "for further consideration of the other elements" (l.361-362). Llama's own quote says the IJ "did not properly apply that standard," which supports `false`. Only a single concurring Ninth Circuit judge would treat nexus as satisfied, and a circuit judge is not the IJ or BIA.

**Confidence.** 5

## D16 — 23-4420-2026-01-20 — protected_ground_particular_social_group

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The claim that was litigated rests on religion: "The abuse frequently occurred when she attempted to attend her church" (l.119-120), and the nexus dispute is whether "religion was at least 'a reason'" (l.400-402, 472-473). The human's evidence (Oscar abused her "because she was going to church") supports a religion ground, not a PSG, so it does not support the human's own `true`. Any PSG theory was dropped: "the BIA noted that Guevara-Serrano's CAT, political opinion, and particular social group arguments were waived, so the BIA's decision did not incorporate or affirm those parts of the IJ's analysis" (l.419-422). Neither the majority nor the concurrence treats the claim before the court as PSG-based.

**Weaknesses.** The same sentence (l.419-422) shows that she did raise "particular social group arguments" before the IJ, which the IJ analyzed. The codebook asks whether "the claim is based at least in part on" PSG membership and does not exclude waived theories. On a plain reading, the claim was based in part on a PSG at the agency level, so llama's "Not mentioned in the opinion" is factually wrong. Llama may have reached the right value for the wrong reason, or simply the wrong value.

**Confidence.** 30

## D18 — 24-631-2025-08-27 — past_persecution_death_threats

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** Nobody in the opinion threatens to kill Ibarra-Perez. The incident the human relies on involves a displayed gun and a forced ride, and the men gave him a choice "to work for them as a drug mule or to pay them $500 per month" (l.314-324). Their only parting words were "We'll find you." (l.326). That is extortion or recruitment, not a death threat. The only mention of death is from bystanders: other immigrants "told him he could pay, work for the criminal groups, disappear and end up dead, or turn himself in" (l.327-331). That is advice from third parties, not a threat from the persecutors. The dissent describes it the same way: "three men allegedly demanded that he work as a drug mule. The men did not physically harm Ibarra-Perez" (l.905-908), and "three men demanded that he act as a drug mule or hand over a fee" (l.2067-2068). The Cuba history mentions only unspecified "threats" (l.191-193).

**Weaknesses.** Showing a gun while forcing someone into a truck is an implied threat of lethal force. A coder could reasonably treat armed abduction with "We'll find you" as a death threat in substance. The unspecified "threats" in Cuba over "two decades" (l.191-192) might have included death threats, but the opinion does not say. Llama's "Not mentioned in the opinion" overstates a close question.

**Confidence.** 60

## D19 — 24-631-2025-08-27 — past_persecution_physical_violence

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote is verbatim: "Ibarra-Perez fled Cuba after two decades of beatings, surveillance, threats, and harassment because of his opposition to the Castro regime." (l.191-193). "Beatings" is the first example of physical violence the codebook lists. The IJ also "found that Ibarra-Perez had suffered past persecution in Cuba on account of his political opinion and granted him withholding of removal to Cuba" (l.232-234), which confirms that the record of past harm was credited. The human probably focused on the Mexico incident, where "[t]he men did not physically harm Ibarra-Perez" (l.907), and missed the Cuba history.

**Weaknesses.** This is an FTCA appeal, not a petition for review, so "petitioner" maps onto a plaintiff-appellant. The facts are allegations "accept[ed] as true" on a Rule 12(b)(1) dismissal (l.185-190), not agency findings. The codebook says "the record describes," however, and allegations count as description. The dissent says that "[a]t no point does Ibarra-Perez claim that he was physically harmed" (l.2068-2069), but in context that refers to Mexico. The beatings get one phrase, with no details.

**Confidence.** 85

## D21 — 19-16487-2020-07-06 — asylum_requested

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The whole case concerns asylum applications. Llama's quote is verbatim: "The Rule creates a bar to asylum, in addition to the asylum bars that already exist in § 1158." (l.929-930). The plaintiffs "are nonprofit organizations that represent asylum seekers" (l.350-351). The court relies on findings that "a significant majority of their clients were now categorically ineligible for asylum" and that East Bay Sanctuary Covenant "focuses on filing affirmative asylum applications" (l.833-846). If the codebook's "petitioner" is read functionally as the asylum seekers whose applications the plaintiffs file and on whose behalf the case is litigated, those people applied for asylum.

**Weaknesses.** There is no petitioner and no application in this case. It is a district-court APA challenge to a rule by organizational plaintiffs (l.5-12, 350-358). The codebook asks whether "Petitioner applied for asylum under INA § 208," and no individual's application is before the court. Llama's quote describes the Rule, not anyone's request for relief. The human's `false` follows the codebook's text.

**Confidence.** 15

## D22 — 19-16487-2020-07-06 — protected_ground_particular_social_group

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The opinion recites the refugee definition, which includes "membership of a particular social group" (l.422-427). Because the Rule categorically bars asylum for a large population of applicants, it necessarily affects claims based on every protected ground, PSG included.

**Weaknesses.** This position is very weak. The codebook asks whether "the claim is based at least in part on" PSG membership. The claim here is an APA and statutory challenge to a rule (l.351-358), not a persecution claim, and it does not rest on any protected ground. Quoting the treaty definition does not make the case a PSG claim. Llama's quote is close but not verbatim: the opinion says "The 1967 Protocol and the 1951 Convention defined a 'refugee'..." (l.422-427), while llama reversed the order. The substance matches.

**Confidence.** 5

## D23 — 19-16487-2020-07-06 — protected_ground_political_opinion

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Same as D22: the refugee definition quoted at l.422-427 includes "political opinion," and the Rule affects asylum seekers asserting that ground.

**Weaknesses.** The same fatal problems as D22 apply. No individual claim is presented, and quoting the statutory definition is not a claim based on political opinion. Llama's quote has the same order reversal.

**Confidence.** 5

## D24 — 18-17274-2021-03-24 — CAT_requested

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The opinion explains that the Rule pushes affected migrants into CAT: "For migrants affected by the Rule, withholding of removal and CAT protection are the only forms of relief available" (l.2205-2206). A plaintiff's declaration describes its clients' "withholding and CAT cases" (l.2731-2733). So the asylum seekers the Organizations represent are seeking CAT protection.

**Weaknesses.** Llama's evidence, "The Organizations sought protection under the Convention Against Torture under 8 C.F.R. §§ 1208.16-1208.18," does not appear in the opinion. It is the codebook definition with "The Organizations" substituted in. The Organizations are legal-services plaintiffs in an APA suit and did not seek CAT protection for themselves. No individual petitioner exists. The codebook's "Petitioner sought ... CAT" is not satisfied.

**Confidence.** 8

## D25 — 18-17274-2021-03-24 — asylum_requested

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The Rule "makes migrants who enter ... categorically ineligible for asylum" (l.707-711), and the Organizations "represent current and future asylum-seekers" (l.756-757; cf. l.103). Their declarations describe clients who "traveled to the southern border of the United States to apply for asylum but now cannot do so" (l.2667-2669). On a functional reading, the people on the petitioner's side of the case sought asylum.

**Weaknesses.** Llama's quote ("The Organizations contend we must affirm the preliminary injunction because the published motions panel order denying a stay ... controls") is genuine (l.827-830), but it concerns precedential effect, not asylum, and does not support the answer. As in D21, there is no petitioner and no application before the court.

**Confidence.** 15

## D26 — 18-17274-2021-03-24 — credibility_finding

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** I can find none. The only "credible" language concerns the "credible fear" screening standard (l.717-726, 2209-2212), which is a legal threshold, not a credibility finding about anyone.

**Weaknesses.** Llama's evidence ("The IJ or BIA made an explicit credibility finding about the petitioner.") repeats the codebook definition and is not in the opinion. No IJ or BIA proceeding is under review. Llama's answer is wrong.

**Confidence.** 2

## D27 — 18-17274-2021-03-24 — nexus_requirement_met

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** None. The opinion does not discuss any IJ or BIA nexus finding.

**Weaknesses.** Llama's evidence repeats the codebook definition verbatim, including the citation to § 208(b)(1)(B)(i), and is not opinion text. There is no agency adjudication of any individual claim. The answer is wrong.

**Confidence.** 2

## D28 — 18-17274-2021-03-24 — persecutor_nongovernmental_actor

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The closest text is a declaration describing unaccompanied children stuck "in Tijuana, a city currently seeing record levels of violence" (l.2670-2673). That implies danger from non-state criminal actors to the population the Organizations serve.

**Weaknesses.** That declaration concerns the Organizations' resource diversion, not any persecution feared by a petitioner. No persecutor of any kind is identified. Llama's evidence repeats the codebook definition and is not in the opinion. The answer is wrong.

**Confidence.** 5

## D29 — 18-17274-2021-03-24 — protected_ground_particular_social_group

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The opinion quotes the refugee definition including "membership in a particular social group" (l.1732-1735). Footnote 9 discusses a policy that "claims based on membership in a putative particular social group defined by the members' vulnerability to harm ... will not establish the basis for asylum" (l.1332-1335).

**Weaknesses.** Both passages are background law. Footnote 9 describes a different case (Grace v. Whitaker) cited for a jurisdictional analogy. Nothing in this case rests on a PSG. Llama's evidence repeats the codebook definition. The answer is wrong.

**Confidence.** 4

## D30 — 18-17274-2021-03-24 — protected_ground_political_opinion

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The opinion quotes the refugee definition, which includes "political opinion" (l.1732-1735).

**Weaknesses.** The quotation is generic. No claim before the court is based on political opinion. Llama's evidence repeats the codebook definition. The answer is wrong.

**Confidence.** 4

## D31 — 18-17274-2021-03-24 — withholding_requested

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** This is the strongest of the 18-17274 items for llama. The opinion reports that the Organizations' clients are in fact pursuing withholding: "more of its clients are being put into more time- and resource-intensive withholding proceedings" (l.1105-1107), persons "are ostensibly being put into 'Withholding-only' proceedings" (l.1101-1102), and "withholding of removal and CAT protection are the only forms of relief available" (l.2205-2206).

**Weaknesses.** Llama's evidence ("The Organizations sought withholding of removal under INA § 241(b)(3).") is the codebook definition rewritten and is false as a description: the Organizations sought an injunction, not withholding. The clients are not parties. There is no petitioner.

**Confidence.** 8

## D32 — 18-17274-2020-02-28 — CAT_requested

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote is verbatim from this opinion: "The Rule will likely result in some migrants being wrongfully denied refugee status in this country. For migrants affected by the Rule, withholding of removal and CAT protection are the only forms of relief available." (l.2049-2052). The Organizations "represent current and future asylum-seekers" (l.466-469), and because of the Rule those people must seek CAT protection instead.

**Weaknesses.** The quote describes the Rule's general effect on unnamed migrants. It does not say that a petitioner requested CAT protection. The case is an organizational APA challenge with no individual applicant. The codebook is not satisfied.

**Confidence.** 8

## D33 — 18-17274-2020-02-28 — asylum_requested

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The Organizations "represent current and future asylum-seekers" and sued to stop a Rule that bars asylum for those who enter between ports (l.466-470). The district court ordered the government "to return to the pre-Rule practices for processing asylum applications" (l.485-488). Asylum is the subject of the case.

**Weaknesses.** Llama's quote is verbatim (l.471-475), but it is about APA notice and comment, not asylum. It does not support the answer. There is no individual petitioner or asylum application.

**Confidence.** 15

## D34 — 18-17274-2020-02-28 — protected_ground_particular_social_group

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote is essentially verbatim: refugees are those who "because of a 'well-founded fear of being persecuted for reasons of race, religion, nationality, membership in a particular social group or political opinion'—are 'unable,' or, because of such fear, 'unwilling to return' to their home countries" (l.1592-1596).

**Weaknesses.** This is the statutory and treaty definition, recited as background. No one's claim in this case rests on a PSG. The answer is wrong.

**Confidence.** 5

## D35 — 18-17274-2020-02-28 — protected_ground_political_opinion

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Same as D34: the verbatim definition at l.1592-1596 includes "political opinion."

**Weaknesses.** The same problems as D34 apply. The answer is wrong.

**Confidence.** 5

## D36 — 18-17274-2020-02-28 — withholding_requested

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The opinion explains that withholding is the fallback for Rule-affected migrants: "For migrants affected by the Rule, withholding of removal and CAT protection are the only forms of relief available" (l.2051-2052). It also reports clients being "put into 'Withholding-only' proceedings" (l.952-958).

**Weaknesses.** Llama's quote is verbatim (l.476-480), but it concerns the Organizations' arbitrary-and-capricious argument and says nothing about withholding. There is no petitioner seeking withholding.

**Confidence.** 8

## D37 — 20-70397-2022-08-12 — persecutor_nongovernmental_actor

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote matches the text: "Ramirez-Cordova contends that she suffered past persecution based on her brother's former bosses asking her 15 or 20 times where he was and threatening to kill her if he did not show up" (l.156-160). The feared persecutors are her brother's private former employers, not state agents. The IJ characterized her fear as private criminality: "The IJ found that Ramirez-Cordova fears crime in general" (l.196). The codebook asks whether persecution "was, or was feared to be, carried out by a non-government actor." Both the claimed past persecution and the feared harm come from these private individuals.

**Weaknesses.** The opinion never says who the "former bosses" were. Without that, "non-government" is an inference, though a strong one, since nothing suggests they were officials. The court rejected the past-persecution claim, but the codebook covers alleged and feared persecution. The human gave no evidence or notes, so it is unclear why `false` was chosen.

**Confidence.** 85

## D38 — 20-70397-2022-08-12 — protected_ground_particular_social_group

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote is verbatim: "The IJ found that Ramirez-Cordova failed to establish a nexus between the harm she fears and her membership in a protected group (i.e., the family unit)." (l.192-194). The IJ also addressed whether she "would be persecuted in Mexico based on her family membership" (l.196-198), and the court notes she did not address whether she "would be persecuted because of her family membership" (l.204-210). A family-unit claim is a PSG claim. The human's own evidence quotes this same passage ("membership in a protected group (i.e. the family unit"), which contradicts the human's `false`. The human may have coded the PSG as failed rather than asserted, but the codebook asks what the claim is based on, not whether it succeeded.

**Weaknesses.** The text says "protected group," not "particular social group." Family is not one of the other four grounds, though, so the only plausible reading is PSG. A coder applying the codebook strictly might want the exact words "particular social group," which do not appear.

**Confidence.** 90

## D39 — 24-5221-2026-05-04 — past_persecution_physical_violence

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The agency considered "Otuya's testimony regarding corruption in Nigeria and an attack on his family in Lagos" (l.74-76), and the court discusses "the motivations behind the attack on his family" (l.87-89). An attack on "his family" may include Otuya himself. The opinion also refers to a "police report" in the record (l.72).

**Weaknesses.** The codebook requires violence "inflicted on the petitioner." The text says only that his family was attacked and never says Otuya was harmed or present. Llama's evidence ("Otuya's testimony regarding an attack on his family in Lagos") shortens the actual phrase but is faithful to it, and it supports family harm only. This is a CAT-only memorandum with no description of the attack. Reading the petitioner into "his family" is speculation.

**Confidence.** 15

## D40 — 22-761-2023-04-20 — bars_one_year_deadline_missed

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The codebook requires that "the opinion notes that the petitioner missed the one-year asylum filing deadline." This opinion expressly declines to address the issue: "In light of our resolution of these claims, we need not reach the parties' arguments concerning the one-year bar to asylum." (fn.2, l.133-136; llama's quote is verbatim). The court makes no finding, and the opinion does not say the BIA found, that he missed the deadline. The human's evidence ("failed to submit a new asylum application as required under 8 C.F.R. § 1003.2(c)(1)," l.101-103) refers to the rule that a motion to reopen must attach the application for relief. It has nothing to do with the one-year deadline, and the human's own note says the answer was "Assumed."

**Weaknesses.** The existence of "the parties' arguments concerning the one-year bar" means the government raised the bar. Santiago Grande's history of a final order and a motion to reopen also suggests his application would be late. A coder could treat "the opinion mentions the one-year bar as an issue in the case" as enough. The codebook says the opinion "notes that the petitioner missed" the deadline, and this one does not.

**Confidence.** 75

## D41 — 14-70905-2020-01-28 — nexus_requirement_met

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The IJ found against nexus: the IJ held that, "even if credible, Margosyan's asylum and withholding of removal claims failed because she failed to show past or future persecution on account of a protected ground" (l.56-60). The BIA adopted the IJ's decision (l.34-36) and invoked the "personal score" theory, which also rejects nexus (fn.2, l.193-200). The human's evidence ("this circumstantial evidence supports a conclusion that Margosyan (if credible) was targeted based on an imputed political opinion," l.186-190) is the Ninth Circuit's conclusion, not an IJ or BIA finding. The court remands rather than finding nexus established, and its conclusion is conditional ("if credible"). The codebook asks what the IJ or BIA found.

**Weaknesses.** Llama's "Not mentioned in the opinion" is wrong as a description, because nexus is discussed at length. Llama's value is right but its stated reason is not.

**Confidence.** 92

## D42 — 14-70905-2020-01-28 — past_persecution_death_threats

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The only threat described against Margosyan is unspecified: "Armenian authorities targeted Margosyan on multiple occasions based on her association with her husband by threatening her, intervening in her employment, raping her, and arresting her." (l.174-178). Nothing says the threats were threats to kill. Killing is mentioned only about her husband's associates: "he and his fellow Freedom Voice party members were being apprehended and killed" (l.170-172). That describes harm to others, not a threat against her. The human's evidence is the "threatening her" sentence, which shows threats but not death threats. The codebook specifically says "death threats."

**Weaknesses.** In a context where party members were being killed, an unspecified threat from the same authorities could reasonably be read as a death threat, and a generous coder might count it. The opinion does not describe the content of the threats, so the record may contain death threats that the memorandum does not mention.

**Confidence.** 72

## D43 — 14-70905-2020-01-28 — protected_ground_particular_social_group

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The claim analyzed is imputed political opinion, not PSG. The court holds the evidence "supports a conclusion that Margosyan (if credible) was targeted based on an imputed political opinion" (l.186-190). The court treats her relationship to her husband as a way of imputing political views to her: "'association with, or relationship to, people who are known to hold a particular political opinion' in order to raise the inference that the persecutors have imputed a political view to [her]" (l.142-148). The human's evidence is this same passage, which is about political opinion, not PSG. "Particular social group" appears only in the quoted statutory list (l.136-138).

**Weaknesses.** Spousal and family relationships often support a separate family PSG claim, and Margosyan may have pled one before the agency. The memorandum does not say. Llama's "Not mentioned" is literally wrong, since the phrase appears in the statutory quotation, although it is never applied to her.

**Confidence.** 85

## D44 — 22-629-2024-02-20 — persecutor_nongovernmental_actor

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The opinion never identifies a persecutor. The past harm is described in the passive voice: he "was assaulted in Mexico when he was eleven years old because he was gay" (l.72-74). The future-risk discussion centers on government contact: "because he is HIV positive, he will have to interact with government officials and medical personnel in attempting to get treatment" (l.85-89). Nothing in the text says the persecutor was a non-government actor. The human's evidence, "Originally persecuted by family member/member of disfavored group," is not supported: no family member appears anywhere in this memorandum. The codebook requires that "the text indicates" a non-government actor, and this text does not.

**Weaknesses.** In context, an assault on an eleven-year-old for being gay was most likely committed by private individuals, and the "disfavored group" framework (l.42-62) usually concerns society-wide hostility that the government does not control. A coder drawing ordinary inferences might mark `true`. The human may have had record knowledge beyond this text, but the text is the only source of truth here.

**Confidence.** 62

## D45 — 17-71346-2020-06-17 — past_persecution_physical_violence

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote matches the text: "While the gang's threatening notes and phone calls and the eventual murder of his uncle were directed at Cruz-Ramirez's family" (l.69-71). The court refers to "the persecution he suffered" (l.65-67) and discusses a "drive-by shooting at his friend's house" (l.85-87). The gang's campaign involved lethal violence aimed at his family, which includes him.

**Weaknesses.** The codebook requires violence "inflicted on the petitioner." The murder was of his uncle and the shooting was at a friend's house. The only harm the text describes as directed at Cruz-Ramirez is notes and phone calls. "The persecution he suffered" is never described as physical. Llama's own quote shows harm to relatives, not to him. This position is weak.

**Confidence.** 10

## D46 — 18-70505-2020-12-07 — credibility_finding

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote is verbatim: "The BIA and IJ's finding that Li's second affidavit was 'inherently unbelievable' is not supported by substantial evidence." (l.98-100). That is an explicit agency finding that the petitioner's own sworn account was not believable, which is a credibility finding about him. The majority treats it as one: footnote 3 applies the rule "When each of the IJ's or BIA's proffered reasons for an adverse credibility finding fails, we must accept a petitioner's testimony as credible" (l.120-124), and it refers to Li's "properly credited allegations" (l.145-147). The dissent likewise defends "the finding that Li's second affidavit was 'inherently unbelievable'" (l.192-194). The IJ's reasons included skepticism about whether Li "kept documents in his car" and his inability to recall amounts paid (l.108-127). Those are classic credibility reasons.

**Weaknesses.** In the motion-to-reopen context, "inherently unbelievable" is a term of art (Bhasin) for whether affidavit facts must be accepted as true. It is technically distinct from a credibility determination based on testimony. The finding is about a document, the "second affidavit," rather than about Li as a witness. A coder who reads "credibility finding" as the testimonial adverse-credibility determination in asylum merits proceedings could code `false`. The court calls it an "adverse credibility finding" only by analogy ("Cf.").

**Confidence.** 70

## D48 — 18-70084-2020-07-17 — past_persecution_physical_violence

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote is verbatim: "As many as seven members of his family in Honduras have suffered gang attacks, including rape, brutal beatings and shootings." (l.88-91). The record therefore describes serious physical violence connected with the petitioner's family.

**Weaknesses.** The codebook requires violence "inflicted on the petitioner." The victims described are family members. Coto Ortiz's own risk is entirely prospective ("were he to return to Honduras he would have multiple targets on his back," l.84-86). No past violence against him is described. The answer is wrong.

**Confidence.** 8

## D49 — 18-70084-2020-07-17 — protected_ground_particular_social_group

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** This is a CAT-only case. Coto Ortiz "petitions for review of the Board of Immigration Appeals' (BIA) denial of relief under the Convention against Torture (CAT)" (l.44-48), and the court grants "deferral of removal under the CAT" (l.138-140). CAT protection has no protected-ground element, so no claim in this case is "based on" membership in a PSG in the codebook's sense. Family and prison-gang tattoos appear only as risk factors for torture: "Because of his family membership, he would be a target for gangs ... petitioner bears tattoos that would make him a target" (l.86-94), which the court aggregates "from all sources" (l.104-108). The human's evidence describes reasons he is at risk, not a PSG ground for asylum or withholding. Llama's "Not mentioned" is accurate: the phrase "particular social group" does not appear.

**Weaknesses.** The codebook does not limit the feature to asylum or withholding. "Based at least in part on membership in a particular social group" could be read to cover any claim where family membership drives the risk, and family membership is the classic PSG. A coder could reasonably mark `true`. He may also have raised PSG-based asylum or withholding claims below, which a CAT-only memorandum would not mention.

**Confidence.** 62

## D50 — 24-2787-2025-05-16 — nexus_requirement_met

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The court expressly says nexus was not decided: "We leave the remaining elements of past persecution (that 'the persecution was on account of one or more protected grounds' and that 'the persecution was committed by the government, or by forces that the government was unable or unwilling to control') to be addressed on remand." (l.185-193). It speaks of the presumption arising "if it is determined on remand that Petitioners experienced past persecution on account of a protected ground" (l.313-317). The IJ denied all relief and found no past persecution (l.62-64, 150-154). No IJ or BIA nexus finding is described. The human's evidence (the "not supporting the Nicaraguan government" statement, l.99-103, and the IJ's finding of repeated targeting after a protest, l.244-250) shows strong evidence of political motive. But the IJ's targeting finding concerns future-persecution risk, and the court uses it to show an internal contradiction, not as a nexus finding.

**Weaknesses.** The IJ's finding that "Nicaraguan parapolice repeatedly targeted Petitioners for three years after they attended a single protest in April 2018" (l.246-249) could be read as an implicit factual finding of political motive. The codebook, however, asks whether the IJ or BIA found that petitioners established nexus, and the court says that question remains open. Llama's "Not mentioned in the opinion" is wrong as a description, because nexus is explicitly mentioned as reserved.

**Confidence.** 92

## D51 — 24-2787-2025-05-16 — persecutor_nongovernmental_actor

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** Llama's quote is verbatim: "paramilitary officers assaulted Lester with a large rock that dislocated his foot" (l.99). The opinion repeatedly identifies paramilitaries and "parapolice" as actors distinct from the police: "Nicaraguan police and parapolice 'continue to carry out acts of harassment, intimidation, and violence'" (l.236-239), "close confrontations with paramilitaries" (l.113-115, 173), and "paramilitaries continued to search for Petitioners" (l.250). Paramilitaries are by definition irregular, non-state forces. The court also leaves open whether "the persecution was committed by the government, or by forces that the government was unable or unwilling to control" (l.189-191), so the non-government alternative is live. The codebook asks only whether the text "indicates" that persecution was "or was feared to be" carried out by a non-government actor. The paramilitary assault and search fit that.

**Weaknesses.** The text treats these actors as instruments of the Ortega regime. The paramilitaries told Lester his injury was "what [he got] for not supporting the Nicaraguan government" (l.101-103). The opinion refers to "paramilitary officers" and to "[a]n officer" in the parapolice stop (l.74-78), and it frames the case as "the Ortega regime's killing and torture of its political opponents" (l.109-111). Pro-government parapolice acting with state backing are functionally government agents, which explains the human's `false`. Officers who imprisoned Alba's father were plainly state actors (l.87-93). This item turns on how one classifies state-aligned paramilitaries, and the opinion's framing favors treating them as government.

**Confidence.** 45

## D52 — 24-2787-2025-05-16 — protected_ground_particular_social_group

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** Every protected-ground reference in the opinion is political: the threats came "after participating in an April 2018 antigovernment march" (l.68-70), and the court refers to "violence targeted at perceived political dissidents" (l.177), "persecution against perceived political opponents" (l.203-205), and "Threats on one's life, within [the] context of political and social turmoil" (l.285-287). "Particular social group" never appears. The human's evidence ("threatened to harm [Alba's father] and his family," l.267-269) shows that family members were threatened, and the reason given is political: "if they did not stop participating in the protests." Threats against a family for its political activity are political-opinion persecution. They do not create a family-PSG claim.

**Weaknesses.** Threats directed at "his family" (l.91-97, 267-269) could support a family PSG theory, and the petitioners may have pled one. The court leaves protected grounds generally to remand (l.185-193) without listing them, so a PSG theory may exist in the record that the memorandum does not mention.

**Confidence.** 80

## D53 — 20-71340-2021-05-10 — past_persecution_physical_violence

**Position.** Llama: `false`. Human: `true`.

**Argument & evidence.** The only past events described are "the death threats and attempted abduction Avila-Arias suffered" (l.69-70). An attempted abduction is by definition one that did not succeed, and the opinion describes no beating, shooting, stabbing or injury. The codebook's examples are completed physical violence ("beatings, shootings, stabbings, or similar harm"). The dissent summarizes the record as "threats or harm in Mexico" that the IJ refused to credit at all: the IJ "could put no weight on Avila-Arias's incredible testimony that he had been a victim of threats or harm in Mexico" (l.490-499). The expert's statements about the cartel's intent to "capture him, hurt him, most likely torture him" (l.101-103) concern the future. The human's evidence describes an attempted abduction, not inflicted violence.

**Weaknesses.** Most attempted abductions involve some physical force, such as grabbing or restraint, and a coder could treat it as "similar harm." The dissent's word "harm" (l.499) is unspecific and may refer to physical harm in the full record. Llama's "Not mentioned in the opinion" overstates: an attempted abduction is mentioned, and whether it counts is the real question.

**Confidence.** 70

## D54 — 19-71833-2021-03-23 — bars_one_year_deadline_missed

**Position.** Llama: `true`. Human: `false`.

**Argument & evidence.** The opinion turns on missed deadlines: the court lacks jurisdiction because the BIA's order "was issued on November 2, 2018, and Petitioners did not file this petition for review until July 22, 2019" (l.45-50), citing the rule that "[a] petition for review must be filed not later than 30 days after the date of the final order of removal" (l.51-57). Llama's first quote is genuine.

**Weaknesses.** The deadline at issue is the 30-day deadline for filing a petition for review, not the one-year asylum filing deadline under § 1158(a)(2)(B). The opinion never mentions asylum timing, the one-year bar, or even asylum by name ("application for relief from removal," l.61-63). The answer is wrong.

**Confidence.** 2

---

## Confidence summary

| ID | Case | Feature | Llama | Conf. |
|---|---|---|---|---|
| D01 | 21-70493 | CAT_requested | F | 3 |
| D02 | 21-70493 | asylum_requested | F | 3 |
| D03 | 21-70493 | withholding_requested | F | 3 |
| D04 | 23-3858 | credibility_finding | T | 85 |
| D05 | 23-3858 | past_persecution_death_threats | T | 40 |
| D06 | 16-72752 | bars_one_year_deadline_missed | T | 3 |
| D07 | 20-72806 | nexus_requirement_met | F | 92 |
| D08 | 20-72806 | persecutor_nongovernmental_actor | T | 78 |
| D09 | 20-72806 | protected_ground_PSG | F | 35 |
| D10 | 19-70961 | asylum_requested | F | 25 |
| D12 | 15-71553 | asylum_requested | T | 93 |
| D13 | 15-71553 | credibility_finding | F | 15 |
| D14 | 15-71553 | protected_ground_political_opinion | F | 92 |
| D15 | 23-4420 | nexus_requirement_met | T | 5 |
| D16 | 23-4420 | protected_ground_PSG | F | 30 |
| D18 | 24-631 | past_persecution_death_threats | F | 60 |
| D19 | 24-631 | past_persecution_physical_violence | T | 85 |
| D21 | 19-16487 | asylum_requested | T | 15 |
| D22 | 19-16487 | protected_ground_PSG | T | 5 |
| D23 | 19-16487 | protected_ground_political_opinion | T | 5 |
| D24 | 18-17274 (2021) | CAT_requested | T | 8 |
| D25 | 18-17274 (2021) | asylum_requested | T | 15 |
| D26 | 18-17274 (2021) | credibility_finding | T | 2 |
| D27 | 18-17274 (2021) | nexus_requirement_met | T | 2 |
| D28 | 18-17274 (2021) | persecutor_nongovernmental_actor | T | 5 |
| D29 | 18-17274 (2021) | protected_ground_PSG | T | 4 |
| D30 | 18-17274 (2021) | protected_ground_political_opinion | T | 4 |
| D31 | 18-17274 (2021) | withholding_requested | T | 8 |
| D32 | 18-17274 (2020) | CAT_requested | T | 8 |
| D33 | 18-17274 (2020) | asylum_requested | T | 15 |
| D34 | 18-17274 (2020) | protected_ground_PSG | T | 5 |
| D35 | 18-17274 (2020) | protected_ground_political_opinion | T | 5 |
| D36 | 18-17274 (2020) | withholding_requested | T | 8 |
| D37 | 20-70397 | persecutor_nongovernmental_actor | T | 85 |
| D38 | 20-70397 | protected_ground_PSG | T | 90 |
| D39 | 24-5221 | past_persecution_physical_violence | T | 15 |
| D40 | 22-761 | bars_one_year_deadline_missed | F | 75 |
| D41 | 14-70905 | nexus_requirement_met | F | 92 |
| D42 | 14-70905 | past_persecution_death_threats | F | 72 |
| D43 | 14-70905 | protected_ground_PSG | F | 85 |
| D44 | 22-629 | persecutor_nongovernmental_actor | F | 62 |
| D45 | 17-71346 | past_persecution_physical_violence | T | 10 |
| D46 | 18-70505 | credibility_finding | T | 70 |
| D48 | 18-70084 | past_persecution_physical_violence | T | 8 |
| D49 | 18-70084 | protected_ground_PSG | F | 62 |
| D50 | 24-2787 | nexus_requirement_met | F | 92 |
| D51 | 24-2787 | persecutor_nongovernmental_actor | T | 45 |
| D52 | 24-2787 | protected_ground_PSG | F | 80 |
| D53 | 20-71340 | past_persecution_physical_violence | F | 70 |
| D54 | 19-71833 | bars_one_year_deadline_missed | T | 2 |

Items argued: 50. Confidence < 50: 31. Confidence >= 50: 19.

Notes for the judge on how reliable llama's evidence strings are:
- **Fabricated or restated definitions:** llama's evidence is not opinion text in D24, D26, D27, D28, D29, D30 and D31. It is the codebook definition reworded. D08 is a paraphrase, not a quotation.
- **Genuine quote that does not support the answer:** D06 (90-day deadline), D25 (motions-panel precedent), D33 and D36 (APA arguments), D54 (30-day petition deadline), D07 (quote concerns the government-control prong, not nexus).
- **"Not mentioned in the opinion" is literally false but the value may still be right:** D07, D41 and D50 (nexus is discussed but was not found by the agency), D43 (PSG appears only in a statutory list). It is false and the value is also likely wrong in D01, D02, D03, D10 and D16.
- **Strongest llama items, where the human likely erred:** D12 (verbatim "applied for asylum"), D38 (the human's own quote shows the family-unit PSG), D04 (footnote 5 says the IJ found him not credible), D14 (no political-opinion content at all), and D07, D41 and D50 (the agency never found nexus).
