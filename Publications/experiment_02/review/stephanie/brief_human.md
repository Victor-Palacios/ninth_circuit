# Advocate brief: the HUMAN labeler (Stephanie) is correct

Scope: all 54 discrepancy items in `method_a_items.json`. Every quotation below was checked against `text/<case_id>.txt`. Line numbers are approximate line numbers in those `.txt` files, which are pdftotext `-layout` output. Printed page numbers ("pg.") are given where the human cited them.

Ground rules I applied: (a) the codebook is applied as written; (b) features 9 and 11 require a finding by the **IJ or BIA**, not by the court of appeals; (c) features 1–8 concern **the petitioner** in the case; (d) a quote that restates the codebook definition, or that is general law (a statute or the Refugee Convention), is not evidence about the petitioner.

Confidence is my honest probability that the human value is correct. I argue each item as hard as the text honestly allows, and I report weaknesses candidly.

---

## D01 — 21-70493-2022-09-14 — CAT_requested

**Position:** Human = TRUE (both LLMs = false, "Not mentioned in the opinion").

**Argument & evidence:** The LLM claim that CAT is "not mentioned" is false on the face of the text. Footnote 1 (lines ~236–238, continuing ~267–271, printed pp. 7–8) reads: "In its remand order to the IJ, the BIA noted that it did not construe our remand order to 'disturb[] [its] prior determination that [Hernandez] did not meet his burden of proving eligibility on the merits of his applications' for withholding of removal or CAT protection. Accordingly, Hernandez's eligibility for those forms of relief is not at issue here." The words "his applications ... for ... CAT protection" can only mean that Hernandez applied for CAT protection, and the BIA decided that application on the merits. This matches the human's citation ("pg. 8 footnotes") exactly.

**Weaknesses:** The mention appears only in a footnote, and the court says CAT is "not at issue here." A labeler who reads "requested" as "at issue before this court" could answer false. The codebook, however, asks whether the petitioner *sought* the protection, not whether it is under review.

**Confidence:** 93

## D02 — 21-70493-2022-09-14 — asylum_requested

**Position:** Human = TRUE (Llama = false; Mistral agrees with the human).

**Argument & evidence:** Line ~156: "The BIA also denied Hernandez's application for asylum concluding that his 2016 domestic-violence conviction was a 'particularly serious crime' that barred him from relief." Line ~221–223: "Hernandez conceded removability and sought cancellation of removal under 8 U.S.C. § 1229b(a) (LPR cancellation) and asylum." Lines ~285–288: "Regarding Hernandez's application for asylum, the IJ concluded that Hernandez was ineligible...". Section "B. Asylum" (line ~604) is devoted to it. Llama's "Not mentioned" is plainly wrong.

**Weaknesses:** None of substance. The human's quote has a typo ("hsi"), but its substance is verbatim.

**Confidence:** 97

## D03 — 21-70493-2022-09-14 — withholding_requested

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The same footnote 1 (lines ~236–238, ~267–271) refers to the BIA's "prior determination that [Hernandez] did not meet his burden of proving eligibility on the merits of his applications' for withholding of removal or CAT protection." An "application for withholding of removal" that was adjudicated "on the merits" means that withholding was sought. "Not mentioned" is false.

**Weaknesses:** As in D01, the mention is in a footnote, and the court excludes the issue from review. The footnote also does not cite § 241(b)(3) by number. Given the context (an asylum and withholding application alongside CAT), however, "withholding of removal" can only mean statutory withholding.

**Confidence:** 93

## D04 — 23-3858-2025-04-23 — credibility_finding

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** This published opinion decides only the firm-resettlement bar to asylum (summary lines ~42–84). The court says it addresses "Oscar's claims for withholding of removal and relief under the CAT in a memorandum disposition filed concurrently with this opinion" (lines ~129–131). The only reference to credibility is footnote 5 (lines ~363–365): "As discussed in the concurrently filed memorandum disposition, the IJ found Oscar to be not credible. For ease of analysis, however, the version of the facts presented in this section is taken from his testimony." The argument for the human is that the credibility finding is neither discussed, analyzed, nor relied on in *this* opinion. It is a cross-reference to a different document, and this opinion expressly sets it aside by assuming his testimony is true. A labeler coding what this opinion decides could reasonably record no credibility finding at issue. Mistral's quote is verbatim, but Llama's is a trimmed version of the same footnote.

**Weaknesses:** This is strong counter-evidence. The codebook asks whether "the IJ or BIA made an explicit credibility finding," and this opinion states in plain words that "the IJ found Oscar to be not credible." It does not matter that the finding is analyzed elsewhere. As written, the definition seems satisfied. I am stretching here.

**Confidence:** 15

## D05 — 23-3858-2025-04-23 — past_persecution_death_threats

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** No death threat is described. The 2014 incident (lines ~342–348): "The men punched and kicked Oscar, pushed his then-girlfriend ... and left only when they heard the sound of a gunshot nearby, threatening to come back 'for real.'" The gunshot was "nearby," not fired by the attackers, and "come back for real" does not state an intent to kill. The 2021 Chile encounter (lines ~391–394): "[W]e never give up. We [are] going to meet again." This is ominous but is not a death threat. No passage uses "kill," "death," or "murder" for any threat against Oscar. Llama's ellipsis-laden quote ("The men... threatening to come back 'for real.'") skips the context and reads a death threat into a vague threat.

**Weaknesses:** "Come back 'for real'" after a beating can reasonably be read as an implied threat of lethal violence, and the codebook does not require the word "kill." The human also coded D18 (Ibarra-Perez: a gun shown, "We'll find you") as a death threat, which is arguably inconsistent with coding false here.

**Confidence:** 50

## D06 — 16-72752-2022-04-26 — bars_one_year_deadline_missed

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** Both LLMs confuse the 90-day deadline for a *motion to reopen* with the one-year *asylum filing* deadline in § 208(a)(2)(B). The opinion is explicit about which deadline is meant (lines ~236–238): "the motion must be filed within 90 days of the removal order. Id. §§ 1229a(c)(7)(A), (C); 8 C.F.R. § 1003.2(c)(2)." Lines ~249–251: "petitioner's motion to reopen was untimely by over sixteen years. He argues, however, that two exceptions to the 90-day deadline excuse the delay." Line ~259: "Petitioner first claims that the 90-day deadline should be equitably tolled." Mistral's own quote says "the 90-day deadline." The opinion never cites § 1158(a)(2)(B) and never mentions a one-year asylum bar.

**Weaknesses:** Someone who wants to reopen in 2013 to file a first asylum application for proceedings from 1997 would in practice face the one-year bar. The opinion, however, never says so, and the feature requires that "the opinion notes" it.

**Confidence:** 92

## D07 — 20-72806-2023-01-12 — nexus_requirement_met

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The best case for the human is that the record and the agency's own findings point to political targeting. The BIA "found that Singh had been verbally accosted once and physically beaten twice ... and that one of these physical beatings was accompanied with a death threat" (lines ~430–434). The attackers were "members of the Congress Party" who demanded he quit the Mann Party (lines ~319–334). The court found "the attacks against Singh were connected with particular threats" (lines ~747–750, printed p. 22, which is the human's quote) and described "a petitioner targeted for his political views" (lines ~885–886).

**Weaknesses:** This is decisive counter-evidence. The codebook requires that the IJ or BIA *found* nexus. The opinion says expressly that they did not reach it: "neither the IJ nor the BIA proceeded to analyze whether Singh had established the other elements" (lines ~270–272), and "Protected grounds ... we clarify that this question still needs to be addressed on remand" (lines ~904–912). The human's quote is the court's past-persecution severity analysis, not a nexus finding. Mistral's quote is from the court-staff summary but is accurate.

**Confidence:** 8

## D08 — 20-72806-2023-01-12 — persecutor_nongovernmental_actor

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** The text strongly indicates that the persecutors were aligned with the party in power and protected by state actors, not ordinary private criminals. When Singh tried to report the first attack, "The police told Singh and his father that something was wrong with Singh for trying to file a false report against the government that was currently in power and that Singh had better leave the police station immediately" (lines ~339–345). The police threatened "we will frame you in a false case and lock you up" (lines ~359–362). The attackers punished him "of attempting to file a report with the police" (lines ~350–351). The court expressly left the government-involvement question open (lines ~889–903): "this prong of the past-persecution analysis has not yet been resolved." Mistral's evidence (Singh's father in India, passport, and country reports) says nothing about who the persecutor was and is non-responsive.

**Weaknesses:** The persecutors are consistently "members of the Congress Party," which the opinion calls "one of India's major political parties" (lines ~263–265). Party members are not government officials. The IJ and BIA found Singh "did not provide evidence that the source of [the] alleged persecution is the Indian government or a government-sponsored entity" (lines ~466–470). The codebook asks whether the text *indicates* a non-government actor, and on the most natural reading it does. Llama's characterization is accurate.

**Confidence:** 22

## D09 — 20-72806-2023-01-12 — protected_ground_particular_social_group

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The claim is framed partly on family association. Lines ~258–262 (printed p. 8, which the human cited): "Singh asserts that he suffered past persecution and has a well-founded fear of future persecution due to his familial association with his brother, who is a member of the Shiromani Akali Dal Party (Mann Party), and his own affiliation with that Party." Lines ~908–910: "Singh argues that he was attacked for his own attributed political opinion and his association with his brother." The text lists the two theories separately ("his own attributed political opinion" *and* "his association with his brother"), which implies that the family-association theory is distinct from political opinion. In Ninth Circuit doctrine, family is the paradigmatic PSG. The record supports the theory: the Congress Party attacked his brother Harpreet and "demanded to know where his older brother was" (lines ~312–321). "Not mentioned" is too strong: the family basis for the claim is stated twice.

**Weaknesses:** The words "particular social group" never appear in connection with Singh's claim (they appear only in the statutory quotation at line ~540). "Familial association with" a party member can be read as the classic route to *imputed political opinion* rather than a PSG claim, and the political framing dominates the opinion. A strict reader who requires an articulated PSG would code false.

**Confidence:** 55

## D10 — 19-70961-2023-08-15 — asylum_requested

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** This is an order denying rehearing, and it presupposes an asylum application. The concurrence describes the panel decision as reviewing "the agency's bottom-line conclusion that Salguero Sosa failed to establish past persecution" and remanding "to reconsider Salguero Sosa's proffered evidence of past persecution" (lines ~165–170). It locates the requirement in "the asylum and withholding regulations" (lines ~53, ~134, ~190–191). It explains: "When evaluating applications for asylum and withholding of removal, IJs and the BIA determine whether individual applicants have met statutory criteria for relief" (lines ~194–196, printed p. 6, which is the human's quote). The cited regulations are "8 C.F.R. §§ 208.13(b)(1), 208.16(b)(1)" (line ~209), the asylum and withholding past-persecution provisions. Salguero Sosa "contended that the agency was mistaken in what it required him to show to earn relief" (lines ~370–375). The dissent opens: "We have consistently held that we review a denial of asylum based on a failure to show past persecution for substantial evidence" (lines ~862–864), and calls the rule one "governing the analysis of asylum applications" (lines ~899–900). Past persecution matters only in an asylum or withholding claim, so the petitioner must have sought one of them, and the text repeatedly ties this case to asylum.

**Weaknesses:** The order never says in so many words "Salguero Sosa applied for asylum." Every statement is either general law or an inference from the past-persecution framework. "Past persecution" also feeds a withholding-only claim, so the text does not *exclude* the possibility that only withholding was sought. The LLMs' "not mentioned" is literally defensible as to an explicit statement.

**Confidence:** 55

## D11 — 19-70961-2023-08-15 — withholding_requested

**Position:** Human = TRUE (Llama agrees; Mistral = false).

**Argument & evidence:** The same reasoning applies as in D10. The panel decision concerned the "past persecution" inquiry in "the asylum and withholding-of-removal regulations" (lines ~133–134), citing § 208.16(b)(1), the withholding regulation (line ~209), and § 1231(b)(3)(A) (lines ~200–205). Salguero Sosa argued the agency erred "in what it required him to show to earn relief" (lines ~370–375). Llama agrees with the human value, although Llama's quote (the summary at lines ~42–47) does not itself mention withholding.

**Weaknesses:** These are the same inferential weaknesses as in D10. No sentence says that this petitioner sought withholding under § 241(b)(3). The human's evidence ("withholding regulations" pg. 2) is a general phrase from the court-staff summary.

**Confidence:** 55

## D12 — 15-71553-2021-12-14 — asylum_requested

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** The opinion frames the petition as concerning only withholding and CAT: "petitions for review of the order of the Board of Immigration Appeals ('BIA'), which denied his applications for withholding of removal and deferral of removal under the Convention Against Torture" (lines ~190–194). Asylum was disposed of by an aggravated-felony bar that "Alcaraz does not appeal" (lines ~311–315), and it plays no further role.

**Weaknesses:** This is fatal counter-evidence. Llama's quote is verbatim (lines ~295–297): "Alcaraz conceded inadmissibility, but applied for asylum, withholding of removal, and protection under CAT." The codebook asks whether the petitioner "applied for asylum," and he did. That he abandoned asylum on appeal does not change that. Mistral's "not mentioned" is wrong.

**Confidence:** 5

## D13 — 15-71553-2021-12-14 — credibility_finding

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The IJ made an explicit, if partial, credibility finding. Lines ~336–338 (printed p. 10, which the human cited): "Although the IJ found Alcaraz 'credible as far as testifying to the harm he suffered while in the custody of the [Mexican] police,' the IJ determined that Alcaraz had not proven that 'the harm he suffered is tantamount to torture'." The court also refers to "the IJ's credibility determination as to Alcaraz" (lines ~609–610). In addition, the IJ expressly credited "the probation report over Alcaraz's testimony" (lines ~325–326). The codebook asks for an "explicit credibility finding," not an "adverse" one. Both LLMs answer a different question: their evidence ("The IJ did not make an adverse credibility determination," cf. lines ~297–298) shows only that there was no *adverse* finding, which is fully consistent with a positive, explicit finding.

**Weaknesses:** The opinion's central theme is the *absence* of an explicit credibility determination: Alcaraz's claim that his testimony should be deemed true "in light of the absence of any express adverse credibility determination" (lines ~200–202), and the Ming Dai discussion (lines ~560–599). A reader could view the partial "credible as far as..." language as a limited factual acceptance, not a general credibility finding.

**Confidence:** 72

## D14 — 15-71553-2021-12-14 — protected_ground_political_opinion

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The only harm in the record is inflicted by state agents: "five policemen beat him 'all over' with '[t]heir clubs' for 'about eight hours'" (lines ~275–276), described as "police mistreatment" and "police brutality" (lines ~627–631, printed pp. 17–18, which the human cited). One could argue that sustained, punitive state violence carries an implicit imputation of hostility to the state.

**Weaknesses:** This is effectively indefensible. The opinion contains no occurrence of "political," "opinion" (as a protected ground), "protected ground," "on account of," or "nexus" (I searched the full text). The beating followed a fight with his neighbor (lines ~269–277). Nothing in the text suggests political motivation, and the human's evidence ("Police mistreatment") does not concern political opinion.

**Confidence:** 3

## D15 — 23-4420-2026-01-20 — nexus_requirement_met

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** The IJ and BIA found the *opposite* of nexus. The concurrence (lines ~400–402): "the IJ concluded that Guevara-Serrano's religion was neither 'one central reason' nor 'a reason' for Oscar's persecution of her. I interpret the BIA as having incorporated those conclusions into its decision." The majority treated the BIA's decision as resting only on the unable-or-unwilling element and remanded "for further consideration of the other elements of the asylum and withholding inquiries" (lines ~352–355). Llama's quote ("The IJ's withholding analysis cited the correct 'a reason' nexus standard ..., but the IJ did not properly apply that standard," lines ~464–467) is the concurring judge's *criticism* of the IJ's no-nexus finding. It shows that the IJ found no nexus. The concurrence's view that nexus "must be considered satisfied on remand" (lines ~475–476) is one judge's view, not an IJ or BIA finding, and the human's note records exactly this.

**Weaknesses:** Only that a concurrence by an Article III judge would deem nexus met. That is not an IJ or BIA finding under the codebook.

**Confidence:** 88

## D16 — 23-4420-2026-01-20 — protected_ground_particular_social_group

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The text shows that Guevara-Serrano advanced a PSG theory before the agency. The concurrence states (lines ~419–422): "the BIA noted that Guevara-Serrano's CAT, political opinion, and particular social group arguments were waived, so the BIA's decision did not incorporate or affirm those parts of the IJ's analysis." There were "parts of the IJ's analysis" addressing a PSG argument, and the BIA treated them as waived, so the claim was "based at least in part on" PSG membership at the agency level. The facts also fit a gender or domestic-relationship PSG: abuse by her domestic partner (lines ~110–118), and "country conditions report documenting uncontrollable violence against women in Honduras" (lines ~337–338). The LLMs' "Not mentioned" is false: the phrase "particular social group arguments" appears in the opinion.

**Weaknesses:** The human's evidence is the *religion* quote (Oscar called church "of the devil"), which supports religion, not PSG. So the value may be right for the wrong reason. The PSG argument was waived at the BIA and was not before the court of appeals, which decided the case only on the unable-or-unwilling element. A labeler who codes only the grounds live in this court could say false.

**Confidence:** 60

## D17 — 24-631-2025-08-27 — nexus_requirement_met

**Position:** Human = FALSE (Llama agrees; Mistral = true).

**Argument & evidence:** This is an FTCA damages appeal (lines ~40–42), not a petition for review of an IJ or BIA nexus determination. The facts are expressly drawn from the complaint: "we accept as true all of the plausible factual allegations in his complaint ... The following narrative is based on these allegations" (lines ~185–190). The nexus-type statement is therefore an allegation recited at the pleading stage. The opinion never discusses "one central reason" or "a reason," and nexus was never at issue.

**Weaknesses:** This is strong counter-evidence. Mistral's quote is verbatim (lines ~232–234): "The IJ found that Ibarra-Perez had suffered past persecution in Cuba on account of his political opinion and granted him withholding of removal to Cuba." "Persecution ... on account of his political opinion" *is* a nexus finding by an IJ. The IJ later "granted asylum to Ibarra-Perez based on his past persecution in Cuba" (lines ~358–359), which also requires nexus. The government does not dispute these procedural facts. The codebook asks only whether the IJ "found" nexus, and the text says it did.

**Confidence:** 15

## D18 — 24-631-2025-08-27 — past_persecution_death_threats

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The text describes an armed abduction with a lethal implied threat. Lines ~314–325 (printed p. 10, which the human cited): "Another man opened his jacket and showed a gun. The men forced Ibarra-Perez into their truck. One of the men showed Ibarra-Perez photographs taken the day before ... The men told Ibarra-Perez that he had two options—to work for them as a drug mule or to pay them $500 per month. ... They responded, 'We'll find you.'" Displaying a firearm while forcing someone into a vehicle, conveying surveillance, and saying "We'll find you" is a threat of death in substance. Those who knew the situation read it that way: "They told him he could pay, work for the criminal groups, disappear and end up dead, or turn himself in at the U.S. border" (lines ~326–328). The opinion also describes "two decades of beatings, surveillance, threats, and harassment" in Cuba (lines ~191–192), and his declaration "detailed the multiple times [he had been] threatened and extorted while in Mexico" (lines ~220–221). The summary says he was "recruited and threatened by gang members" (lines ~53, ~160). The LLMs' "not mentioned" ignores all of this.

**Weaknesses:** No speaker ever says "we will kill you." The "end up dead" statement comes from other immigrants describing the cartels' options, not from the persecutors. The "threats" in Cuba and Mexico are unspecified. The dissent says "The men did not physically harm Ibarra-Perez" (lines ~907–908). A strict reading requires an explicit threat to kill. The human's coding is also in tension with D05 (false).

**Confidence:** 40

## D19 — 24-631-2025-08-27 — past_persecution_physical_violence

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** The only harm the opinion actually describes, in Mexico, was non-physical. The dissent: "After being removed to Mexico, three men demanded that he act as a drug mule or hand over a fee. At no point does Ibarra-Perez claim that he was physically harmed or subject to a pattern of serious mistreatment" (lines ~2066–2070). Also: "The men did not physically harm Ibarra-Perez" (lines ~907–908). The Cuban "beatings" appear in a single sentence of complaint allegations accepted as true at the Rule 12 stage (lines ~185–192). No incident is described.

**Weaknesses:** This is strong counter-evidence. The majority states "Ibarra-Perez fled Cuba after two decades of beatings, surveillance, threats, and harassment because of his opposition to the Castro regime" (lines ~191–193), quoted verbatim by both LLMs. The codebook asks whether "the record describes past physical violence inflicted on the petitioner, such as beatings," and this sentence does so, if briefly. The IJ found past persecution in Cuba (lines ~232–234). The dissent's "at no point" sentence is about Mexico.

**Confidence:** 12

## D20 — 24-631-2025-08-27 — persecutor_nongovernmental_actor

**Position:** Human = TRUE (Llama agrees; Mistral = false).

**Argument & evidence:** The persecutors in Mexico were criminal-group members. Lines ~312–325: three men in a truck, one showed a gun, demanded he "work for them as a drug mule or to pay them $500 per month" (printed p. 10, which the human cited). Other immigrants told him he could "work for the criminal groups" (lines ~326–327). The summary and the majority call them "gang members" (lines ~53, ~159–160). The dissent: "three men allegedly demanded that he work as a drug mule" (lines ~905–906). Mistral's "Not mentioned" is wrong.

**Weaknesses:** Llama reaches the right value with the wrong evidence: its quote about extortion "by Mexican police officers and other authorities" (lines ~195–198) describes *government* actors and would not by itself support the feature. The Cuban persecution was by the Castro regime (government). Neither point defeats the feature, because the codebook needs only that some past or feared persecution was by a non-government actor.

**Confidence:** 88

## D21 — 19-16487-2020-07-06 — asylum_requested

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** There is no petitioner and no asylum applicant in this case. The caption lists "EAST BAY SANCTUARY COVENANT; AL OTRO LADO; INNOVATION LAW LAB; CENTRAL AMERICAN RESOURCE CENTER, Plaintiffs-Appellees" (lines ~6–11) against government defendants. "Plaintiffs are nonprofit organizations that represent asylum seekers. They brought suit in district court seeking an injunction against enforcement of the Rule" (lines ~350–352). Llama's quote ("The Rule creates a bar to asylum, in addition to the asylum bars that already exist in § 1158," line ~929) describes the challenged regulation, not an application by anyone.

**Weaknesses:** The codebook does not say what to do with non-petition cases, and someone might argue "not applicable" rather than "false." The organizations' clients are asylum seekers, but no individual application is described or adjudicated.

**Confidence:** 93

## D22 — 19-16487-2020-07-06 — protected_ground_particular_social_group

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** There is no individual "claim." Llama's quote is the treaty definition of "refugee" (lines ~420–427: "defined a 'refugee' as someone who is 'unable' or 'unwilling' to return ... for reasons of race, religion, nationality, membership of a particular social group or political opinion"). It is background law that lists all five grounds and says nothing about any claimant. On Llama's logic, every asylum opinion that quotes § 1101(a)(42) would code all five grounds true.

**Weaknesses:** Minimal. The only weakness is the same "not applicable vs. false" ambiguity as in D21.

**Confidence:** 94

## D23 — 19-16487-2020-07-06 — protected_ground_political_opinion

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** This is identical to D22. The only basis offered is the same treaty definition (lines ~420–427), which is a general legal standard and not an individual claim. The plaintiffs are organizations challenging a rule on statutory, APA and procedural grounds (lines ~352–357).

**Weaknesses:** Same as D22.

**Confidence:** 94

## D24 — 18-17274-2021-03-24 — CAT_requested

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's "evidence" ("The Organizations sought protection under the Convention Against Torture under 8 C.F.R. §§ 1208.16-1208.18.") does not appear in the opinion. It is the codebook definition with "Petitioner" replaced by "The Organizations," which is a fabrication. It is also nonsensical, because organizations cannot seek CAT protection. The plaintiffs are "Legal services organizations representing asylum-seekers ('the Organizations') [who] sued to prevent enforcement of the Rule" (lines ~102–104). The CAT discussion in the opinion (lines ~1880–1893) is general law contrasting CAT and withholding standards with asylum.

**Weaknesses:** None of substance beyond the "not applicable" framing.

**Confidence:** 96

## D25 — 18-17274-2021-03-24 — asylum_requested

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's quote is real (lines ~827–830: "The Organizations contend we must affirm the preliminary injunction because the published motions panel order denying a stay ... controls our decision") but irrelevant. It concerns the precedential effect of a motions-panel order and says nothing about any asylum application. No petitioner exists. The parties are organizational plaintiffs and government defendants (caption, lines ~6–30).

**Weaknesses:** The opinion is entirely *about* asylum eligibility under the Rule. A labeler might conflate "the case concerns asylum" with "asylum was requested." The codebook is about the petitioner's application, and there is none.

**Confidence:** 95

## D26 — 18-17274-2021-03-24 — credibility_finding

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's evidence is the codebook definition copied verbatim ("The IJ or BIA made an explicit credibility finding about the petitioner."). It is not text from the opinion. This is a district-court preliminary-injunction appeal, so there was no IJ or BIA proceeding and no witness credibility at issue. The "credible" hits in the text concern the "credible fear" screening standard (e.g., lines ~717–726), not a credibility finding.

**Weaknesses:** None.

**Confidence:** 97

## D27 — 18-17274-2021-03-24 — nexus_requirement_met

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama again copies the codebook definition as its "evidence." There is no IJ or BIA decision in this case and no nexus determination about any person.

**Weaknesses:** None.

**Confidence:** 97

## D28 — 18-17274-2021-03-24 — persecutor_nongovernmental_actor

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's evidence is the codebook definition verbatim, a fabrication. No individual's persecution is described. The case is an APA challenge brought by organizations (lines ~102–104).

**Weaknesses:** The opinion may describe asylum seekers generally fleeing gang or cartel violence in passing. That would be generic description, not "the petitioner's" past persecution.

**Confidence:** 96

## D29 — 18-17274-2021-03-24 — protected_ground_particular_social_group

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama copies the codebook definition. The only PSG-related language in the opinion is general: the statutory refugee definition (lines ~1732–1736) and a reference to rules on "claims based on membership in a putative particular social group" (line ~1332). Neither concerns any claimant.

**Weaknesses:** None of substance.

**Confidence:** 96

## D30 — 18-17274-2021-03-24 — protected_ground_political_opinion

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** This is the same as D29. Llama copies the codebook definition. The only political-opinion text is the statutory definition (lines ~1732–1736).

**Weaknesses:** None of substance.

**Confidence:** 96

## D31 — 18-17274-2021-03-24 — withholding_requested

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's "evidence" ("The Organizations sought withholding of removal under INA § 241(b)(3).") is the codebook definition with the subject changed, and it does not appear in the opinion. Withholding is discussed only generally (lines ~1880–1893: "The INA's withholding-of-removal, 8 U.S.C. § 1231(b)(1), and Convention Against Torture ('CAT') protections ...") and in the organizations' description of their workload (lines ~1102–1107).

**Weaknesses:** None.

**Confidence:** 96

## D32 — 18-17274-2020-02-28 — CAT_requested

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's quote is real (lines ~2049–2053: "The Rule will likely result in some migrants being wrongfully denied refugee status in this country. For migrants affected by the Rule, withholding of removal and CAT protection are the only forms of relief available."). It is part of the public-interest analysis about migrants in general. It is not a request by any petitioner. The plaintiffs are four organizations (lines ~470–472).

**Weaknesses:** None beyond the "not applicable" framing.

**Confidence:** 93

## D33 — 18-17274-2020-02-28 — asylum_requested

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's quote (lines ~472–476: "the Organizations ... argued that the Rule was likely unlawful because it was issued without public notice and comment or complying with the thirty-day grace period required by the Administrative Procedure Act") describes an APA procedural argument by organizations. It has nothing to do with an asylum application.

**Weaknesses:** Same as D25: the subject matter is asylum policy.

**Confidence:** 94

## D34 — 18-17274-2020-02-28 — protected_ground_particular_social_group

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's quote is the general statutory and Convention refugee definition (lines ~1590–1595: "refugees are all individuals who—because of a 'well-founded fear of being persecuted for reasons of race, religion, nationality, membership in a particular social group or political opinion'—are 'unable,' ..."). It is not a claim by any party.

**Weaknesses:** None of substance.

**Confidence:** 94

## D35 — 18-17274-2020-02-28 — protected_ground_political_opinion

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** This is the same generic definition as D34 (lines ~1590–1595). No individual claim is based on political opinion.

**Weaknesses:** None of substance.

**Confidence:** 94

## D36 — 18-17274-2020-02-28 — withholding_requested

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** Llama's quote is real (lines ~476–481: "The Organizations also argued that the Rule conflicts with the plain text of the INA and is arbitrary and capricious because it constitutes a severe departure from the Board of Immigration Appeals's and the Ninth Circuit's interpretation of asylum practices"). It does not mention withholding at all, let alone a request for it.

**Weaknesses:** None.

**Confidence:** 94

## D37 — 20-70397-2022-08-12 — persecutor_nongovernmental_actor

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** The best argument is that the agency found no persecution at all and characterized her fear as generalized crime, not persecution by an identified actor. "The IJ found that Ramirez-Cordova fears crime in general" (lines ~111–114). The IJ found her testimony "imprecise" and found that the repeated encounters "undercut any claim of persecution" (lines ~106–108). The court calls her claim of likely harm "speculation" (lines ~104–106). If there was neither past persecution nor a cognizable feared persecution, one can argue there is no "persecutor" to classify.

**Weaknesses:** This is very strong counter-evidence. The codebook asks whether persecution "was, or was feared to be, carried out by a non-government actor," and that does not require the agency to have accepted the claim. Her claim is that "her brother's former bosses" repeatedly asked where he was and threatened "to kill her if he did not show up" (lines ~93–95). These are plainly private actors, and nothing suggests government involvement. Both LLM quotes are verbatim.

**Confidence:** 8

## D38 — 20-70397-2022-08-12 — protected_ground_particular_social_group

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** The only argument is that the PSG theory failed. The IJ "found that Ramirez-Cordova failed to establish a nexus between the harm she fears and her membership in a protected group (i.e., the family unit)" and that she "fears crime in general" (lines ~111–114). A labeler might code PSG false where the agency rejected the family-based claim as really being about general crime.

**Weaknesses:** This is essentially fatal. The codebook asks whether "the claim is based at least in part on membership in a particular social group," not whether the claim succeeded. The claim was based on "her membership in a protected group (i.e., the family unit)" (line ~112), and the human's *own* evidence quotes that line. Family is a PSG. Both LLM quotes are verbatim.

**Confidence:** 5

## D39 — 24-5221-2026-05-04 — past_persecution_physical_violence

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** The codebook requires violence "inflicted on the petitioner." The only violence mentioned is "an attack on his family in Lagos" (lines ~74–76) and "the motivations behind the attack on his family" (lines ~87–89). Neither says Otuya himself was attacked. This is a CAT deferral case about *future* torture by "Otuya's former criminal boss" (lines ~109–113). Llama's quote ("Otuya's testimony regarding an attack on his family in Lagos") accurately quotes the text, but by its own words it concerns his family.

**Weaknesses:** "An attack on his family" could include Otuya if he was present. The opinion is too terse to rule that out, but nothing in the text says he was harmed.

**Confidence:** 85

## D40 — 22-761-2023-04-20 — bars_one_year_deadline_missed

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The opinion expressly notes that the one-year bar was in dispute. Footnote 2 (lines ~133–136): "In light of our resolution of these claims, we need not reach the parties' arguments concerning the one-year bar to asylum." The one-year bar is litigated only when the government contends the application is untimely. Santiago Grande was seeking to *reopen* removal proceedings in order to apply for asylum for the first time on a pandemic-era theory ("deportees from the United States during the Covid-19 Pandemic," lines ~97–101). That is necessarily years after his arrival, given that he had a removal order and a U.S. family (lines ~73–77). The opinion thus notes a one-year-bar issue that exists only because he filed late.

**Weaknesses:** This is strong counter-evidence. The codebook requires that the opinion "notes that the petitioner missed" the deadline. The footnote says the court did *not* reach the one-year arguments, and it never states that he missed the deadline. The human's own evidence ("failed to submit a new asylum application as required under 8 C.F.R. § 1003.2(c)(1)," lines ~101–103) concerns the motion-to-reopen filing requirement, not the one-year bar, and the human's note says "Assumed." Both LLMs quote the footnote accurately.

**Confidence:** 30

## D41 — 14-70905-2020-01-28 — nexus_requirement_met

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The court held that the IJ's no-nexus ruling "was not supported by substantial evidence" (lines ~132–138). It also said that "this circumstantial evidence supports a conclusion that Margosyan (if credible) was targeted based on an imputed political opinion" (lines ~186–190, printed p. 5, the human's quote). The BIA's rationale (a "personal score" with her husband) was rejected as resting on "inapposite" cases (footnote 2, lines ~194–200).

**Weaknesses:** This is fatal under the codebook, which requires that the *IJ or BIA* found nexus. The text says the opposite: the IJ found that "Margosyan's asylum and withholding of removal claims failed because she failed to show past or future persecution on account of a protected ground" (lines ~58–60, quoted accurately by Mistral). The court's disagreement, plus a remand, is not an agency finding, and even the court's statement is conditional ("if credible").

**Confidence:** 8

## D42 — 14-70905-2020-01-28 — past_persecution_death_threats

**Position:** Human = TRUE (Llama = false; Mistral agrees with the human).

**Argument & evidence:** Lines ~170–178: "Margosyan's husband fled Armenia, because he and his fellow Freedom Voice party members were being apprehended and killed. Thereafter, Armenian authorities targeted Margosyan on multiple occasions based on her association with her husband by threatening her, intervening in her employment, raping her, and arresting her." The threats came from authorities who were "apprehend[ing] and kill[ing]" members of her husband's party, and they were accompanied by rape and arrest. In that context, they carry a mortal menace. Mistral reads the passage the same way. Llama's "Not mentioned" is wrong at least as to threats generally.

**Weaknesses:** The opinion never says that the threats were threats *to kill*. "Threatening her" is unspecified, and the killings were of her husband's colleagues, not threats to her. A strict reading of "death threats" requires an explicit threat to her life, which the text does not contain.

**Confidence:** 30

## D43 — 14-70905-2020-01-28 — protected_ground_particular_social_group

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The claim rests on her *relationship* to her husband: authorities "targeted Margosyan ... based on her association with her husband" (lines ~174–176). The IJ failed to consider "Margosyan's 'association with, or relationship to, people who are known to hold a particular political opinion'" (lines ~142–148, printed p. 4, the human's quote). Targeting on the basis of a spousal or family relationship is the substance of a family-based PSG.

**Weaknesses:** This is strong counter-evidence. The opinion consistently frames the relationship as a route to *imputed political opinion*: "targeted her on account of an imputed political opinion" (lines ~140–142) and "targeted based on an imputed political opinion" (lines ~188–190). "Particular social group" appears only in the statutory list (lines ~136–138). The human's own quote is about political opinion. Nothing indicates that a PSG was pleaded.

**Confidence:** 12

## D44 — 22-629-2024-02-20 — persecutor_nongovernmental_actor

**Position:** Human = TRUE (Llama = false; Mistral agrees with the human).

**Argument & evidence:** The feared persecution is society-wide hostility toward gay men, and the past harm was an assault when he was 11. Lines ~72–76: "Estrada-Hernandez presented testimony that he was assaulted in Mexico when he was eleven years old because he was gay." Lines ~83–89: he "would ... frequent gay areas and seek gay companions" and his HIV treatment would bring "his status as a gay man to the attention of strangers." The "disfavored group" framework (lines ~48–62) turns on how "serious and widespread the threat of persecution to the group" is. An assault on an 11-year-old because he was gay, and danger from "strangers," indicate private rather than state actors. Llama's "Not mentioned" ignores the assault entirely.

**Weaknesses:** The opinion never identifies who assaulted him or who would persecute him in the future. The human's note ("Originally persecuted by family member") is **not supported by the text**: no family member is mentioned. The text also mentions interaction with "government officials and medical personnel" (lines ~85–89), which points toward state exposure as well. "Indicates" is satisfied only by inference.

**Confidence:** 45

## D45 — 17-71346-2020-06-17 — past_persecution_physical_violence

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** No physical violence against the *petitioner* is described. Llama's own quote shows this (lines ~67–71): "the gang's threatening notes and phone calls and the eventual murder of his uncle were directed at Cruz-Ramirez's family." The other violence is "the drive-by shooting at his friend's house" (lines ~85–87). The uncle's murder and a shooting at a friend's house are violence against others. The gang's interest was "to extort money from [Cruz-Ramirez and his] family" (lines ~59–61).

**Weaknesses:** The court refers to "the persecution he suffered" (lines ~65–67), which might imply some harm to him. The opinion does not specify it, and the only harms it lists are notes, calls, and violence to others.

**Confidence:** 88

## D46 — 18-70505-2020-12-07 — credibility_finding

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** The finding at issue is the motion-to-reopen standard that an *affidavit* is "inherently unbelievable" (lines ~98–100). This is a distinct doctrine in reopening cases (Bhasin), not a credibility determination about a petitioner's testimony. Li never testified at a merits hearing. This is a "pro se motion to reopen his 2012 in abstentia removal" order (lines ~29–31), and the IJ decided it on paper: "the IJ did not invite supplemental briefing or hold a hearing before finding Li's affidavit 'inherently unbelievable'" (footnote 4, lines ~159–161). The court itself treats adverse credibility only by analogy: "Cf. Kaur v. Ashcroft ... ('When each of the IJ's or BIA's proffered reasons for an adverse credibility finding fails ...')" (footnote 3, lines ~121–124). "Cf." signals an analogous, not identical, proposition.

**Weaknesses:** "Inherently unbelievable" is in substance a judgment that Li's sworn statements are not believable, which is a credibility finding in plain English. The court's footnote 3 imports the credibility rule ("we must accept a petitioner's testimony as credible") and speaks of Li's "properly credited allegations" (lines ~146–147). The codebook says "explicit credibility finding about the petitioner," and a finding that his own affidavit is unbelievable is arguably exactly that.

**Confidence:** 40

## D47 — 18-70084-2020-07-17 — nexus_requirement_met

**Position:** Human = TRUE (Llama agrees; Mistral = false).

**Argument & evidence:** The opinion ties the risk to identity. "Because of his family membership, he would be a target for gangs" and his "prison gang membership" tattoos "would make him a target not only for gangs but also for police and death squads" (lines ~84–96). It says that "the BIA appeared to agree—that petitioner would more likely than not face severe pain and suffering if returned" (lines ~100–102). The human's reading is that the agency effectively accepted that he would be targeted *because of* his family and gang identity.

**Weaknesses:** This is very strong counter-evidence. It is a CAT-only case (lines ~46–52: "petitions for review of the Board of Immigration Appeals' (BIA) denial of relief under the Convention against Torture"), and CAT has no nexus requirement. The opinion never mentions "central reason," "a reason," "on account of," or nexus. The BIA "appeared to agree" only about the likelihood of severe harm, not about its cause. Llama agrees with the human but supports the value with a likelihood-of-harm quote that has nothing to do with nexus. The human's quote ("chances ... virtually nonexistent") is about likelihood, not motive.

**Confidence:** 10

## D48 — 18-70084-2020-07-17 — past_persecution_physical_violence

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** The violence described was inflicted on *family members*, not on the petitioner. Lines ~88–92: "As many as seven members of his family in Honduras have suffered gang attacks, including rape, brutal beatings and shootings." The LLMs quote this sentence verbatim, and it says "members of his family." The codebook requires violence "inflicted on the petitioner." The rest of the opinion concerns *future* risk ("he would have multiple targets on his back," lines ~84–86).

**Weaknesses:** Essentially none on the text. One might argue that "brutal beatings and shootings" of seven relatives is so central to his claim that a loose coder would count it, but the codebook is explicit.

**Confidence:** 88

## D49 — 18-70084-2020-07-17 — protected_ground_particular_social_group

**Position:** Human = TRUE (Llama = false; Mistral agrees with the human).

**Argument & evidence:** The claimed basis of the risk is explicitly group membership. "Because of his family membership, he would be a target for gangs" (lines ~86–88). "As a result of his own prison gang membership petitioner bears tattoos that would make him a target" (lines ~92–96). "Family membership" is the paradigmatic PSG, and former gang members with tattoos is a recognized (if often rejected) proposed PSG. Both quotes are verbatim, and the human cited printed p. 3. Llama's "Not mentioned" is incorrect: the words "family membership" are in the text.

**Weaknesses:** This is a CAT-only claim. Protected grounds are legally irrelevant to CAT, and the opinion never uses the phrase "particular social group." The codebook's "claim is based ... on membership in a PSG" presupposes an asylum or withholding claim, so a strict coder would say false because there is no protected-ground claim at all.

**Confidence:** 50

## D50 — 24-2787-2025-05-16 — nexus_requirement_met

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The IJ's factual findings, adopted by the BIA under Burbano (lines ~48–53), establish political motive in substance. The IJ found "the testimony and declarations of Petitioners to be credible and gave the evidence full weight" (lines ~65–67). That testimony includes the paramilitaries telling Lester "that [was] what [he got] for not supporting the Nicaraguan government" (lines ~99–103, printed p. 3, the human's quote), and Alba's father being told he was "incarcerated because he did not support the Nicaraguan government" (lines ~87–90). The court relies on "the IJ's factual finding that Nicaraguan parapolice repeatedly targeted Petitioners for three years after they attended a single protest in April 2018" and that "paramilitaries continued to search for Petitioners" (lines ~246–252, printed pp. 6–7, the human's quote). An IJ who credits testimony that the persecutors stated a political reason has effectively found that political opinion was a central reason.

**Weaknesses:** This is decisive counter-evidence. The court says expressly: "We leave the remaining elements of past persecution (that 'the persecution was on account of one or more protected grounds' and that ...) to be addressed on remand" (lines ~185–193, quoted accurately by Mistral). The IJ denied relief and made no nexus finding. The codebook requires that the IJ or BIA *found* nexus, and crediting testimony is not the same as finding nexus.

**Confidence:** 12

## D51 — 24-2787-2025-05-16 — persecutor_nongovernmental_actor

**Position:** Human = FALSE (both LLMs = true).

**Argument & evidence:** Every persecutor in this opinion is the Nicaraguan state or its instrument, acting expressly on the government's behalf. Alba was "stopped and searched by parapolice" and "An officer grabbed Alba's cellphone ... and said that officers 'were going to review her phone to see if she had anything against the government'" (lines ~74–85). Alba's father was "imprisoned" and told by "officers" he was "incarcerated because he did not support the Nicaraguan government" (lines ~87–90). Imprisonment is a state act. "[P]aramilitary officers assaulted Lester ... telling Lester 'that [was] what [he got] for not supporting the Nicaraguan government and the [Nicaraguan Institute of Social Security]'" (lines ~99–103). The threats are placed in "the history and context of the Ortega regime's killing and torture of its political opponents" (lines ~109–111). The IJ "recognized that Nicaraguan police and parapolice 'continue to carry out acts of harassment, intimidation, and violence toward perceived enemies of the regime with impunity'" (lines ~236–239). In context, "parapolice" and "paramilitary officers" operating with impunity for the regime are government agents, not private actors. The LLMs' quote ("paramilitary officers assaulted Lester") omits the officers' own statement that they acted for the government.

**Weaknesses:** "Paramilitaries" and "parapolice" are formally non-state groups, and the codebook does not distinguish government-sponsored irregulars. The court left open whether "the persecution was committed by the government, or by forces that the government was unable or unwilling to control" (lines ~189–193), which suggests the agency had not resolved whether these actors were government actors. A coder could also count the "robbery" (line ~113) as non-government conduct.

**Confidence:** 70

## D52 — 24-2787-2025-05-16 — protected_ground_particular_social_group

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The text shows that the threats targeted the family as a unit. Officers "threatened that if he 'continued supporting the marches, they would kill him and his family'" and warned they "did not want to see any [of his] family member[s] protesting" (lines ~91–97). The court stresses the IJ's finding that officials "threatened to harm [Alba's father] *and his family*" (lines ~267–269, emphasis in original; printed p. 7, the human's quote). The court added that emphasis itself, which treats family membership as a basis for targeting. Petitioners include Alba, the daughter of the threatened man.

**Weaknesses:** This is strong counter-evidence. The opinion never uses "particular social group." Every motive stated in the text is political ("not supporting the Nicaraguan government," "perceived political dissidents," lines ~177–178). The family threat is a means of political coercion, not persecution because of family membership. The court's emphasis on "and his family" addresses whether the threats were *targeted at Petitioners*, not a PSG theory.

**Confidence:** 12

## D53 — 20-71340-2021-05-10 — past_persecution_physical_violence

**Position:** Human = TRUE (both LLMs = false).

**Argument & evidence:** The BIA addressed "the circumstances surrounding the death threats and attempted abduction Avila-Arias suffered" (lines ~68–70, printed p. 2, the human's quote). An abduction attempt is an attempt to seize a person by force, which is physical violence of the "similar harm" kind the codebook contemplates. The word "suffered" confirms it happened to him. The dissent adds that he testified he "had been a victim of threats or harm in Mexico" (lines ~498–499). The LLMs' "Not mentioned in the opinion" is false: the attempted abduction is expressly mentioned.

**Weaknesses:** The opinion does not describe any contact, injury, or force. An "attempted" abduction may have been thwarted before any violence. The codebook's examples (beatings, shootings, stabbings) involve completed bodily harm. The IJ also found Avila-Arias's "entire testimony" incredible (lines ~489–491), although the codebook asks what the record describes, not whether it was believed.

**Confidence:** 35

## D54 — 19-71833-2021-03-23 — bars_one_year_deadline_missed

**Position:** Human = FALSE (Llama = true; Mistral agrees with the human).

**Argument & evidence:** The only deadline in the opinion is the 30-day deadline to file a *petition for review*. Lines ~49–57: "Petitioners did not file this petition for review until July 22, 2019. See Singh v. Lynch ... ('A petition for review must be filed not later than 30 days after the date of the final order of removal. This deadline is mandatory and jurisdictional.')". Llama's own quote is about that 30-day jurisdictional deadline and the motion to reconsider (lines ~59–63). It has nothing to do with § 208(a)(2)(B). The opinion never mentions asylum timing or a one-year bar.

**Weaknesses:** None.

**Confidence:** 96

---

## Summary table

| ID | Case | Feature | Human | Conf. |
|---|---|---|---|---|
| D01 | 21-70493 | CAT_requested | T | 93 |
| D02 | 21-70493 | asylum_requested | T | 97 |
| D03 | 21-70493 | withholding_requested | T | 93 |
| D04 | 23-3858 | credibility_finding | F | 15 |
| D05 | 23-3858 | death_threats | F | 50 |
| D06 | 16-72752 | one_year_deadline | F | 92 |
| D07 | 20-72806 | nexus_met | T | 8 |
| D08 | 20-72806 | nongov_actor | F | 22 |
| D09 | 20-72806 | PSG | T | 55 |
| D10 | 19-70961 | asylum_requested | T | 55 |
| D11 | 19-70961 | withholding_requested | T | 55 |
| D12 | 15-71553 | asylum_requested | F | 5 |
| D13 | 15-71553 | credibility_finding | T | 72 |
| D14 | 15-71553 | political_opinion | T | 3 |
| D15 | 23-4420 | nexus_met | F | 88 |
| D16 | 23-4420 | PSG | T | 60 |
| D17 | 24-631 | nexus_met | F | 15 |
| D18 | 24-631 | death_threats | T | 40 |
| D19 | 24-631 | physical_violence | F | 12 |
| D20 | 24-631 | nongov_actor | T | 88 |
| D21 | 19-16487 | asylum_requested | F | 93 |
| D22 | 19-16487 | PSG | F | 94 |
| D23 | 19-16487 | political_opinion | F | 94 |
| D24 | 18-17274 (2021) | CAT_requested | F | 96 |
| D25 | 18-17274 (2021) | asylum_requested | F | 95 |
| D26 | 18-17274 (2021) | credibility_finding | F | 97 |
| D27 | 18-17274 (2021) | nexus_met | F | 97 |
| D28 | 18-17274 (2021) | nongov_actor | F | 96 |
| D29 | 18-17274 (2021) | PSG | F | 96 |
| D30 | 18-17274 (2021) | political_opinion | F | 96 |
| D31 | 18-17274 (2021) | withholding_requested | F | 96 |
| D32 | 18-17274 (2020) | CAT_requested | F | 93 |
| D33 | 18-17274 (2020) | asylum_requested | F | 94 |
| D34 | 18-17274 (2020) | PSG | F | 94 |
| D35 | 18-17274 (2020) | political_opinion | F | 94 |
| D36 | 18-17274 (2020) | withholding_requested | F | 94 |
| D37 | 20-70397 | nongov_actor | F | 8 |
| D38 | 20-70397 | PSG | F | 5 |
| D39 | 24-5221 | physical_violence | F | 85 |
| D40 | 22-761 | one_year_deadline | T | 30 |
| D41 | 14-70905 | nexus_met | T | 8 |
| D42 | 14-70905 | death_threats | T | 30 |
| D43 | 14-70905 | PSG | T | 12 |
| D44 | 22-629 | nongov_actor | T | 45 |
| D45 | 17-71346 | physical_violence | F | 88 |
| D46 | 18-70505 | credibility_finding | F | 40 |
| D47 | 18-70084 | nexus_met | T | 10 |
| D48 | 18-70084 | physical_violence | F | 88 |
| D49 | 18-70084 | PSG | T | 50 |
| D50 | 24-2787 | nexus_met | T | 12 |
| D51 | 24-2787 | nongov_actor | F | 70 |
| D52 | 24-2787 | PSG | T | 12 |
| D53 | 20-71340 | physical_violence | T | 35 |
| D54 | 19-71833 | one_year_deadline | F | 96 |

Items with confidence below 50: **20** of 54 (D04, D07, D08, D12, D14, D17, D18, D19, D37, D38, D40, D41, D42, D43, D44, D46, D47, D50, D52, D53).

Patterns the judge should weigh:
- **Where the human is strongest:**
  - Llama on the three East Bay organizational-challenge opinions (D21–D36) gives evidence that is either the codebook definition copied verbatim (D26–D30) or the codebook definition with "The Organizations" substituted for the subject (D24, D31). The rest is general refugee law or quotes about something else, such as APA arguments (D25, D33, D36).
  - The LLMs also confuse deadlines (the 90-day reopening deadline and the 30-day petition-for-review deadline taken as the one-year bar, D06 and D54). They treat violence against family members as violence against the petitioner (D39, D45, D48), and they miss footnote mentions of relief (D01, D03).
- **Where the human is weakest:**
  - On nexus (D07, D41, D47, D50), the human repeatedly treated the *court's* view of the evidence as an IJ or BIA finding, although the codebook requires an agency finding.
  - In several cases the human's value contradicts the human's own evidence (D38, D43).
  - In others it overlooks plain statements in the text (D04, D12, D17, D19).
  - The human's death-threat coding is internally inconsistent (D05 false vs. D18 and D42 true).
