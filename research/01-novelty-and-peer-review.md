# 01 — Are novel or risky ideas less likely to be funded?

## Bottom line
The international evidence that peer review and bibliometric evaluation penalise novelty is **moderate to strong**. It comes from one randomised field experiment (Boudreau et al. 2016), one large bibliometric study (Wang et al. 2017) and one large observational study of NIH (Packalen & Bhattacharya 2020). The Australian evidence is **moderate on randomness and cost** in peer review (Graves et al. 2011; Herbert et al. 2013). It is **weak or absent on novelty specifically**: I found no Australian study that measures directly whether ARC or NHMRC panels penalise novel proposals. NHMRC's Ideas Grants were designed to reward innovation, but I found no published evaluation of whether they have done so.

## Key evidence

### International: novelty penalised
- **Randomised evaluators score highly novel proposals lower.** Boudreau, Guinan, Lakhani & Riedl (2016) randomly assigned 142 evaluators at a US medical school to 15 proposals each, from a pool of 150. This gave 2,130 evaluator–proposal pairs, all reviewed triple-blind. More novel proposals got lower scores. The effect sat in the right tail of novelty; at low novelty levels, scores actually rose slightly with novelty. The authors state the effects "can be interpreted as causal". Evaluators also scored proposals close to their own expertise more harshly: distance accounted for 1.1 points on a 10-point scale.
  - Citation: Boudreau KJ, Guinan EC, Lakhani KR, Riedl C (2016). *Management Science* 62(10):2765–2783. doi:10.1287/mnsc.2015.2285. Open copy: https://pmc.ncbi.nlm.nih.gov/articles/PMC5062254/ (Abstract; §1; novelty results §4.2, Table 5).
  - Caveat: the setting was small seed grants for an endocrine-disease call ($1M in total) inside one institution. The novelty regressions use a 689-pair subsample (host-university submitters only). The novelty coefficients (β ≈ −2.7) come from a summary of the later sections, not verbatim text, so re-check Table 5 before quoting them.
- **Highly novel papers are more likely to become big hits, but only in the long run.** Wang, Veugelers & Stephan studied 773,311 Web of Science articles from 2001. They defined "highly novel" as the top 1% of each field on new, distant combinations of journals that a paper cites. 89% of papers make no new combination at all.
  - Odds of becoming a top-1% cited paper (over a 15-year window) were **39.82% higher** for highly novel papers than for comparable non-novel papers (§5.2, Table 4 col. 1).
  - Highly novel papers are **less likely to be top cited in windows shorter than 3 years**. Their advantage appears only from year 4 (Table 5, Fig. 2A).
  - Citations are more dispersed for highly novel papers (**+14.90%**), so the payoff is riskier.
  - Highly novel papers have **62.37% higher odds** of being highly cited in *foreign* fields, but lower odds in their home field.
  - They appear in journals with **~18.11% lower Impact Factor** than comparable non-novel papers (Table 6).
  - Citation: Wang J, Veugelers R, Stephan P (2017). "Bias against novelty in science: A cautionary tale for users of bibliometric indicators." *Research Policy* 46(8):1416–1436. Figures above are from the NBER WP 22180 version (April 2016), https://www.nber.org/papers/w22180, pp. 14–16. Check them against the published version before quoting; they may differ slightly.
  - Why it matters: grant panels that score on track record (journal impact, short-run citations) will systematically under-rate novel researchers.
- **NIH funds "edge science" with a lag, and has become more conservative.** Packalen & Bhattacharya used more than 24M MEDLINE papers. Among US papers from 2010–2016:
  - The NIH funding rate is **over 60%** for work building on 10–25-year-old ideas.
  - It is **about 50%** for work building on very recent ideas, and also for work building only on well-established ideas.
  - In the 1990s, work on very recent ideas was not funded less. The decline since then is significant (P < 0.001).
  - The authors conclude NIH "has thus become more conservative over time".
  - Citation: Packalen M, Bhattacharya J (2020). "NIH funding and the pursuit of edge science." *PNAS* 117(22):12011–12016. https://pmc.ncbi.nlm.nih.gov/articles/PMC7275727/ (Fig. 1, Fig. 2, Discussion).
  - Caveats: this is observational and based on publications, not applications, so it mixes NIH's preferences with what scientists apply for. The novelty tilt shrinks once you control for idea type (Fig. 4).

- **NIH peer review penalises risky grants at renewal: the largest and most recent study.** Across more than 100,000 NIH R01 renewal cycles (1980–2015), grants in the top decile of risk-taking were renewed **4.5–8.3 percentage points less often** than the bottom decile, "a gap of 11 to 19 percent of the mean renewal rate". The penalty is sharper for new investigators. Risk is measured four ways: extreme-tail outcomes, disruptiveness, pivoting, and standing out from one's field.
  - Azoulay P, Greenblatt WH (2025, rev. Oct 2026). "Does peer review penalize scientific risk taking? Evidence from NIH grant renewals." NBER WP 33495. https://www.nber.org/papers/w33495 (Introduction, p. 4).
  - A working paper, not yet peer-reviewed.

### Australian: randomness and cost of peer review
- **NHMRC panel outcomes are partly random.** Graves, Barnett & Clarke re-sampled panel members' scores for 2,705 NHMRC Project Grant proposals from 2009 (45 panels of 7–13 members). 620 proposals (23%) were funded. After allowing for random variability:
  - Only **9% (n=255) were "always funded"**.
  - **29% (n=788) were "sometimes funded"**.
  - **61% (n=1,662) were "never funded"**.
  - Of the 620 proposals actually funded, **59% fell in the "sometimes funded" zone**.
  - The whole exercise cost **A$47.87m**, of which 85% was applicants' time, and **A$17,744 per proposal**.
  - Citation: Graves N, Barnett AG, Clarke P (2011). *BMJ* 343:d4797. https://pmc.ncbi.nlm.nih.gov/articles/PMC3181233/ (Abstract; Results; Tables 1–2).
  - Note: the paper uses a 90% interval for ranks, not 95%.
- **Grant writing consumes enormous researcher time.** For the 2012 NHMRC Project Grant round:
  - Researchers spent an estimated **550 working years (95% CI 513–589)** preparing 3,727 proposals, valued at **AU$66m in salary**. That equals 14% of NHMRC's budget.
  - **731 of 3,570** reviewed proposals were funded, i.e. **20.5%** (the paper rounds this to 21%).
  - A new proposal took **38 working days** on average; a resubmission took 28.
  - More time spent did not raise success (PR 0.91 per extra 10 days, 95% CrI 0.78–1.04).
  - Primary citation: Herbert DL, Barnett AG, Clarke P, Graves N (2013). "On the time spent preparing grant proposals: an observational study of Australian researchers." *BMJ Open* 3(5):e002800. https://pmc.ncbi.nlm.nih.gov/articles/PMC3664356/
  - The *Nature* 495:314 (2013) item, "Australia's grant system wastes time", is a short correspondence summarising this paper. I could not access its text (paywall). **Cite the BMJ Open paper as the primary source.**
- **Streamlining didn't reduce the burden.** In 2014, after NHMRC cut its forms from about 100 pages to about 50, time spent rose to **614 working years** (from 574 in 2012), or **38 days per application**. Barnett AG et al. (2015) *BMJ Open* 5(1):e006912. I verified this only via the QUT/EurekAlert release (https://www.eurekalert.org/news-releases/830323); check it against the paper.

### Australian: ARC criteria weight the person over the idea (historically)
- **ARC Discovery Projects 2016 weightings, verified against the ARC's own selection report:** Investigator(s) **40%**, Project Quality and Innovation **25%**, Feasibility and Benefit **20%**, Research Environment **15%**.
  - The success rate was **17.7%** (635 of 3,584 proposals).
  - The Conversation's "55% track record and environment" is therefore 40% + 15%, which is correct for DP2016.
  - Source: ARC, *Selection Report: Discovery Projects 2016*, "Selection Criteria" and Table 1. Archived at https://web.archive.org/web/2016/http://www.arc.gov.au/selection-report-discovery-projects-2016
- **The weightings have since changed.** DP2020 used Investigator(s) 35%, Project Quality & Innovation 40%, Feasibility 10%, Benefit 15% (ARC DP2020 selection report: https://arc.gov.au/grants/grant-outcomes/selection-outcome-reports/selection-report-discovery-projects-2020). The DP2025 Expression of Interest (EOI) stage used Investigator/Capability 30% and Project Quality & Innovation 70% (https://arc.gov.au/dpei25-selection-report-funding-commencing-2025). Both come from ARC pages via search snippets, because the ARC site timed out for direct fetching; re-check them before citing.
  - **⚠ So the draft's "55% track record vs 25% innovation" is out of date.** It was true for DP2016 but has not been true since at least DP2020. A hostile reader will spot this. Present it as historical, or use the current weightings.
- **"60% of successful DPs led by full professors."** This comes from Brown, Micolich & Burgio's own count ("Are we funding the right researchers in Australia?", *The Conversation*, 2 Nov 2015, https://theconversation.com/are-we-funding-the-right-researchers-in-australia-50064). They report Level E 60%, Level D 18%, Levels B–C 22%. The article gives no method or round. **This is opinion/colour, not an ARC statistic. ARC does not publish lead-CI academic level**; it publishes success rates by career age (years since PhD). Note the author order: Brown is first author, not Micolich.

### NHMRC Ideas Grants (since 2019)
- **Design:** assessed on Research Quality 35%, **Innovation & Creativity 25%**, Significance 20%, Capability 20%. Track record is not assessed separately; "Capability" replaces it. The Innovation & Creativity criterion asks for research that seeks to "challenge and shift current paradigms". Sources: NHMRC Ideas Grants guidelines, as reproduced in university tip sheets, e.g. https://intranet.ecu.edu.au/__data/assets/pdf_file/0012/970689/NHMRC-2025-Ideas-Grants-Tip-Sheet.pdf. Verify against the NHMRC Grant Guidelines PDF; nhmrc.gov.au timed out for me.
- **Funded rates are very low:** about 11% (2019), 9.9% (2020), 9.9% (2021), 11.0% (2022), 11.06% (2023), 10.1% (2024; 223 of 2,261). A blog reports just over 8% for 2026 (unverified). These come from NHMRC outcome factsheets via search snippets, so re-verify them at https://www.nhmrc.gov.au/funding/data-research/outcomes.
- **Early- and mid-career researcher (EMCR) share of awarded grants** is about one-fifth (2019), about 13% (2021) and 15.2% (2022), per NHMRC factsheets via search. These are not directly comparable across years.
- **Have they worked?** **None found.** I found no published NHMRC or independent evaluation testing whether Ideas Grants fund more novel or riskier work than the old Project Grants. At success rates around 10%, the Graves et al. (2011) randomness result implies that "innovation" scoring is probably swamped by noise around the cut-off. That is an inference, not a finding. Barnett's group has argued for a lottery among fundable applications.

### Australian surveys on risk aversion
- **Weak.** There is no dedicated survey. The best available are:
  - a 2019 survey of 548 Australian cardiovascular researchers, in which 69% lacked confidence in NHMRC/NHF peer review;
  - parliamentary testimony that the ARC must "go for low risk", from a House of Representatives Industry, Science & Innovation Committee report, https://aphref.aph.gov.au/house/committee/isi/intresearch/report/chapter5.pdf. The date is not established; check it before citing.

## Counter-evidence and caveats
- **Boudreau is one institution and small grants.** Generalising to ARC/NHMRC panels is an extrapolation. Li (2017, *AEJ: Applied*) finds NIH reviewers who are close to an applicant's field are *better* informed and somewhat biased *towards* close applicants. Expertise can help as well as hurt.
- **Novelty is not the same as quality.** Boudreau et al. say they "are unable to rule out" that very novel proposals really do have lower expected value. A reviewer might reasonably down-weight long shots.
- **Wang et al.'s positive tail** means novel work *does* get recognised eventually. The bias is in short-window evaluation (Journal Impact Factor (JIF), 2–3-year citations), which is what track-record scoring relies on.
- **Packalen & Bhattacharya** cannot separate what NIH prefers from what scientists choose to propose.
- **Australia's funders have already reformed partly:** Ideas Grants exist, and ARC weightings moved towards project quality. A hostile reader will say the system *is* fixing itself. The better reply is that these reforms run *inside* the same committee-consensus model, at around 10% success rates, and are unevaluated.
- **Randomness is not the same as bias against novelty.** Graves et al. show noise, not a systematic tilt. Do not cite them as evidence that novel ideas are penalised.

## Suggested use
- **"The cause"** section: Boudreau (causal, novelty penalised), Wang (bibliometric bias, relevant to track-record scoring), Packalen & Bhattacharya (NIH conservatism trend). Graves and Herbert give Australian evidence that the process is noisy and costly.
- Correct or date the ARC 55/25 weighting claim.
- Ideas Grants: acknowledge them as an attempted fix, and note the absence of evaluation and the ~10% success rate.
