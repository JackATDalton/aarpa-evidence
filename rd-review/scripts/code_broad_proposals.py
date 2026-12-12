"""Analyst-coded broad functional screen; membership decisions are explicit below."""
import csv,json,re,unicodedata
from pathlib import Path
R=Path(__file__).resolve().parent
# number | proposal type | evidence search phrase | interpretation
coding='''101|Explicit ARPA-style body|Independent innovation agency|Independent ARPA-E-inspired innovation agency.
184|Explicit ARPA-style body|like body in Australia|DARPA/ARIA-like Australian body and risk-tolerant mission mechanisms.
201|Explicit ARPA-style body|creation of an Australian Advanced Research Projects Agency|Independent AARPA with empowered program managers.
55|Other institutional or operating model|secure division of the CSIRO|ARIA-inspired research division inside CSIRO.
94|Other institutional or operating model|new National Innovation Agency|Step-change investment agency, national labs and decadal risk portfolios.
150|Other institutional or operating model|mission-oriented careers in the Catalyst Hubs|New sectoral mission-oriented Catalyst Hubs, inspired by Fraunhofer/KAIST.
167|Other institutional or operating model|National Mission Directors|National mission-aligned scale-up platform and mission directors; adjacent to ARPA rather than an ARPA funder.
207|Other institutional or operating model|Establish mission-driven national innovation centres|Mission-driven national innovation centres focused on translation.
211|Other institutional or operating model|adopted the American Advanced Research Projects Agency model|Endorses adopting the ARPA model and multidisciplinary national programs without specifying a new agency.
244|Other institutional or operating model|formation of an independent research funding body|Independent research funding body, agility and targeted mission-based basic research.
296|Other institutional or operating model|National Land and Water Research Authority|New mission-driven land/water research institution, authority and funding program.
350|Other institutional or operating model|complex, high-risk research challenges|UARC-inspired national-security research organisation.
411|Other institutional or operating model|program lea|Central program-leader model, DARPA-inspired high-risk management and fast failure.
6|Funding program or mechanism|Australian R&D Grand Challenge Program|New Australian grand-challenge program.
30|Funding program or mechanism|mission-driven R&D programs|Shift to mission-driven R&D and public-private co-investment.
37|Funding program or mechanism|Launch mission-oriented R&D programmes|New mission-oriented grand-challenge programs.
42|Funding program or mechanism|Blue Sky Research Fund|DARPA-inspired blue-sky high-risk research fund.
61|Funding program or mechanism|special-purpose funds would provide decade-long|Decade-long special-purpose national mission funds.
69|Funding program or mechanism|sovereign wealth-style fund|Strategic research/innovation investment fund in a mission-led investment proposal.
120|Funding program or mechanism|Strategic Research Fund|New long-term strategic research fund and frontier grants for speculative work.
143|Funding program or mechanism|national funding stream for NAMs|Dedicated non-animal-model funding stream including high-risk early-stage work.
160|Funding program or mechanism|start-up funds or innovation insurance|High-risk R&D through startup funds or innovation insurance.
168|Funding program or mechanism|Challenge-Driven Innovation Consortia|Catapult/mission-led challenge consortia and patient strategic capital.
170|Funding program or mechanism|Establish a mission-based fund|New non-medical mission-based research fund.
175|Funding program or mechanism|mission-oriented funding with shared risk|Mission-oriented public-private funding and shared-risk patient capital.
195|Funding program or mechanism|launching a National Challenges program|New mission-driven national challenges program.
196|Funding program or mechanism|dedicated National Pain Research Initiative|National pain mission under MRFF or a standalone fund.
215|Funding program or mechanism|Reinvigorate the CRC program|Redesign CRC funding for pre-VC high-risk entrepreneurship and sector transformation.
221|Funding program or mechanism|Long-term exploratory grants|Long-term exploratory grants for high-risk disability research.
225|Funding program or mechanism|considering mission-driven government R&D funding|Shift from broad incentives towards mission-driven direct government investment.
255|Funding program or mechanism|introducing a high-risk, high-gain funding stream|Dedicated high-risk funding stream targeting early inventions.
256|Funding program or mechanism|Establish moonshot grant schemes|New high-risk high-reward moonshot grants.
258|Funding program or mechanism|Fund multi-year, cross-sector missions|Multi-year milestone-driven health/genomics missions using DARPA/BARDA examples.
265|Funding program or mechanism|more R&D-focused funds like Breakthrough Victoria|More mission-driven deep-tech investment funds; adjacent investment mechanism.
273|Funding program or mechanism|mission-driven, increased R&D funding|Expand long-term mission-driven funding for scale-up and deep-tech.
274|Funding program or mechanism|dedicated centre for integrated energy R&D|New integrated energy centre and billion-dollar breakthrough-research allocation.
276|Funding program or mechanism|Expanding scaleup capital, patient investment, and mission-driven programs|Expand mission-driven programs and long-term deep-tech grants.
300|Funding program or mechanism|dedicated centre for integrated energy R&D|Billion-dollar energy breakthrough-research allocation and dedicated centre.
307|Funding program or mechanism|mission-driven national innovation challenges|New moonshot-oriented national innovation challenges/competitions.
322|Funding program or mechanism|grand challenge|Consolidated funding and programmatic management through grand challenges.
333|Funding program or mechanism|An SBIR-like program would create|New challenge/procurement-style SBIR instrument for high-risk collaborations.
334|Funding program or mechanism|Expanding mission-driven funding models and challenge-based grants|Expand challenge grants and mission-driven funding.
348|Funding program or mechanism|Government Matching|Government philanthropic matching supporting early-stage/high-risk and mission-based research; adjacent funding instrument.
358|Funding program or mechanism|mission-oriented research programs aimed at solving grand challenges|Large-scale long-term national grand-challenge programs.
363|Funding program or mechanism|Establishing a Fund, similar to the MRFF|New endowment-style non-medical priority fund supporting high-risk long-term research; also ARIA-inspired translation.
369|Funding program or mechanism|offer high-risk, high-reward grants|Dedicated high-risk/blue-sky grants and longer research funding horizons.
375|Funding program or mechanism|Biotechnology for National Security fund|New national-security biotechnology fund and expanded DARPA-like challenge programs.
389|Funding program or mechanism|methods such as sandpits|New/expanded challenge-solving sandpit funding; adjacent collaborative instrument.
393|Funding program or mechanism|consider how these models could unlock|Recommends considering DARPA/ARIA long-horizon portfolio approaches; exploratory rather than a specific new agency.
397|Funding program or mechanism|Long term, mission based funding|Combine/align public schemes into long-term mission-based funding and larger grand challenges.
413|Funding program or mechanism|one 'moonshot' idea per Minister|A moonshot challenge for every minister/department, modelled on the autonomous-rover challenge.
417|Funding program or mechanism|targeted investment in mission-driven innovation centres|New mission-driven national innovation centres and long-term mission programs.
420|Funding program or mechanism|mission-based centres of excellence|New integrated energy R&D centre using US national laboratories as a model.
428|Funding program or mechanism|Mission-oriented policies|New MRFF-scale non-medical mission-oriented research fund, alongside a coordinating agency.
433|Funding program or mechanism|expanding programs like the Business Research and Innovation Initiative|Expand BRII for SME challenges and high-risk R&D.
437|Funding program or mechanism|Mission-Driven Funding Pool|Large mission-driven funding pool, retaining successful programs, plus DARPA-inspired PFRA reform.
438|Funding program or mechanism|Mission-Focused Programs|Dedicated mission-focused emerging-technology grants and translational centres.
444|Funding program or mechanism|National Flagships, Grand Challenges|Advocates national flagship/grand-challenge/mission funding models; broad design rather than a named agency.
447|Funding program or mechanism|mission-led programs that target clearly defined societal challenges|Inclusive mission programs with defined societal challenges.
460|Funding program or mechanism|Sovereign Capability Moonshot Program|New $2.5bn moonshot program.
464|Funding program or mechanism|Driving impact through mission-directed national research efforts|Mission-directed national research investment and government philanthropic matching.
465|Funding program or mechanism|tranche or stage-gated funding should be implemented|New tranche/stage-gated funding for breakthrough projects and high-risk blue-sky work.
470|Funding program or mechanism|Develop mission-based funding|Mission-based long-term research funding and independent bold-research funders.
472|Funding program or mechanism|promote a DARPA-style project|Department-led DARPA-style challenge projects and competitive processes.
398|Funding program or mechanism|establish national grand challenges|New national grand challenges linking discovery to industry/societal problems.
406|Funding program or mechanism|National AI R&D Missions and Grant Programs|Dedicated AI national missions, grand challenges and foundational-research grants.
204|Funding program or mechanism|National Mission for Future Crop|New national crop/community resilience mission with an integrated cross-disciplinary initiative.
104|Funding program or mechanism|Shift toward outcome-driven grants|Redesign grants for fast failure/iteration and increase high-risk support.
189|Funding program or mechanism|mission-oriented challenges, could be broadened|Broaden targeted mission/challenge-based university-industry grant programs.
436|Funding program or mechanism|learning from models such as the Defence Advanced Research Projects Agency|DARPA/SBIR-inspired procurement and capability-building reform; not a new ARPA agency.
174|Funding program or mechanism|stage gated project funding|Introduce/adopt stage-gated funding and fail-fast mechanisms.
188|Funding program or mechanism|expanding funding programs that support pilot projects|Expand targeted proof-of-concept/pilot support for high-risk energy innovations.'''
rows={int(r['number']):r for r in csv.DictReader((R/'results.csv').open())};out=[]
for line in coding.splitlines():
 n,category,phrase,interpretation=line.split('|');n=int(n);r=rows[n]
 t=(R/'text'/f"{r['id']}.txt").read_text();t=re.sub(r'\s+',' ',''.join(c for c in unicodedata.normalize('NFKC',t) if unicodedata.category(c)!='Cf'))
 m=re.search(re.escape(phrase),t,re.I)
 if not m:print('MISSING',n,phrase);continue
 out.append(dict(number=n,respondent=r['respondent'],category=category,interpretation=interpretation,url=r['url'],evidence_phrase=phrase,excerpt=t[max(0,m.start()-170):m.end()+350]))
assert len(out)==len(coding.splitlines()),'Fix unmatched evidence phrases'
assert len(out)==len({x['number'] for x in out})
from collections import Counter
summary={'definition':'Broad functional proposals to introduce, expand or substantially redesign high-risk, moonshot, mission/challenge-based research funding or delivery. Includes existing-body reforms, research centres, grant schemes, investment funds, procurement challenges and exploratory adoption of overseas models. Not a count of calls for a new agency, or endorsements of a specific AARPA design.','review_method':'Corpus-wide expanded keyword screening; analyst review/coding of relevant passages. One submission counted once. Judgement-based and not independently double-coded; reported as an identified minimum, not an official exhaustive policy-support statistic.','count':len(out),'denominator':392,'percent':round(len(out)/392*100,1),'categories':dict(Counter(x['category'] for x in out)),'items':sorted(out,key=lambda x:x['number'])}
(R/'broad-proposals-coded.json').write_text(json.dumps(summary,indent=2))
print({k:v for k,v in summary.items() if k!='items'})
