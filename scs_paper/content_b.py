"""Revised text, Section 6 to the end. FIG:n marks a figure slot filled by build_revision.py."""
from docx_kit import p, eq, table

B = {}
B[153] = p("6.1 Calibrated Parameters and the Developing-Country Cost Premium", "h2")
B[156] = ''
B[158] = p("Three points about these values matter for what follows.")
B[159] = p("**1. Labour slopes can be partly checked.** Regressing the log of the proposed 2026 grade wage on the scores of the 12 tasks gives slopes of 0.053 on intensity (s.e. 0.015) and 0.073 on skill (0.010), close to the calibrated 0.063 and 0.061. The slope on complexity is −0.018 (0.007), not +0.031. Wage grades informed the skill scores, so the agreement on skill is partly built in. A negative η₁ would widen the complexity gap.", "item")
B[160] = p("**2. Automation slopes cannot be checked.** We found no source that prices automated stations across tasks of different complexity and skill. δ₁, δ₂ and φ are assumptions.", "item")
B[162] = p("**The developing-country cost premium**")
B[163] = p("The benchmark automation cost of USD 9.81 per hour exceeds a counterfactual of USD 7.50 without Bangladesh-specific frictions by USD 2.31, or 30.8% (Figure 3, top panel). The sources support the existence and direction of each component; the amounts are our allocations:")
B[164] = p("• Import duty, TTI and clearing on equipment: USD 0.78 (8.0% of the total).", "item")
B[165] = p("• Floor works and three-phase supply: USD 0.42 (4.3%).", "item")
B[166] = p("• Digital and technical training: USD 0.35 (3.6%).", "item")
B[167] = p("• Transition and line reorganisation: USD 0.30 (3.1%).", "item")
B[168] = p("• Diesel backup: USD 0.24 (2.4%). With 20% of hours on backup and a gap of BDT 23.27/kWh between diesel and grid power, this corresponds to a load of about 6.3 kW.", "item")
B[169] = p("• Duty on spare parts and visiting technicians: USD 0.22 (2.2%).", "item") + \
    p("The capitalised components imply an outlay of about USD 122,000 per station (6.71 × 18,200 hours), which lies within the USD 80,000–250,000 per production line quoted by iFactory (2026). A line may contain several stations, so this is a check on the order of magnitude only.")
B[173] = ''
B[175] = ''
B[182] = 'FIG:2'
B[185] = 'FIG:3'
B[191] = ''
B[197] = ''
B[205] = p("6.6 Robustness", "h2")
B[207] = ''
B[220] = p("The results support cautious uses. They indicate where to look and which quantities to measure; they do not give targets.")
B[225] = ''
B[284] = None
B[288] = ''
B[291] = p("Appendix B: Provenance of Every Input", "h1")
B[296] = ''
REFS_ADD = {
 "CEDb": "BRAC University Centre for Entrepreneurship Development (CED). (2024b). *MiB Impact Report 2022–24*. https://ced.bracu.ac.bd/wp-content/uploads/2024/11/MiB-Impact-Report-2022_24_Final.pdf",
 "Bangladesh Sangbad": "Bangladesh Sangbad Sangstha (BSS). (2026, December 7). Report on November 2026 consumer price inflation (Bangladesh Bureau of Statistics data). https://www.bssnews.net/business/454277",
 "IFC": "International Finance Corporation (IFC) & International Labour Organization (ILO). (2025). *Creating Better Jobs for Women and Boosting Productivity in Bangladesh's Garment Factories: An Assessment of the Gender Equality and Returns Program*. https://betterwork.org/wp-content/uploads/Final_GEAR-Report_July-16-2025.pdf",
 "MiB": "Mapped in Bangladesh (MiB). (2025). *MiB Booklet 2025*. BRAC University. https://info.mappedinbangladesh.org/wp-content/uploads/MiB-Booklet_2025_V11.pdf",
 "FE1": "The Financial Express. (2026a, December 12). Draft recommendations propose Tk 17,000 minimum wage for RMG workers. https://thefinancialexpress.com.bd/trade/draft-recommendations-propose-tk-17000-minimum-wage-for-rmg-workers",
 "FE2": "The Financial Express. (2026b, August 26). June spread remains unchanged at 5.7pc. https://thefinancialexpress.com.bd/bangladesh/june-spread-remains-unchanged-at-57pc",
}

B[154] = p("Table 5 lists the calibrated slopes. An earlier version reported them as OLS estimates with standard errors, *p*-values and *R*² of 0.998 and 0.971. We no longer report those statistics, because the regressions were run on costs constructed from the same task scores and size multipliers.")
B[155] = p("Table 5: Calibrated Cost Parameters (Reference Factory, 2026)", "cap")
B[157] = table([["Parameter","ln $c_A$","ln $c_L$","Gap (automation − labour)","Fall in the automation slope that would close the gap"],
    ["Intercept (at τ = 0)","1.5604","1.4636","—","—"],["Intensity: φ, η₀","−0.0767","+0.0628","−0.1395","—"],
    ["Complexity: δ₁, η₁","+0.2073","+0.0305","+0.1768","85%"],["Skill: δ₂, η₂","+0.1788","+0.0612","+0.1176","66%"]],[2600,1300,1300,1900,1900]) + \
    p("Note: Calibration values, not estimates. Confidence intervals and tests for δ₁ − η₁ and δ₂ − η₂ would have no sampling basis. The last column shows instead how far each automation slope would have to fall for Condition (3) to fail.", "note")
B[161] = p("**3. Condition (3) holds by construction.** The calibration assumes it, so it cannot confirm it. Section 6.4 sets the resulting order of tasks against published evidence.", "item")
B[170] = p("6.2 The Frontier as a Break-Even Crew", "h2")
B[171] = p("The slopes in Table 5 give the normal vector of the frontier, **n̂** = (−0.1395, +0.1768, +0.1176), so $R_i$ = −0.1395$x_i$ + 0.1768$y_i$ + 0.1176$z_i$. Complexity carries the largest weight per unit of score. Equation (18) turns each index into a break-even crew (Table 6).")
B[172] = p("Table 6: Break-Even Crew by Task (Workers Replaced per Automated Station)", "cap")
B[174] = table([["Task","$R_i$","2026 wage, *r* = 0","2026 wage, *r* = 4%","2023 wage, *r* = 0","No Bangladesh premium","5–95% range"],
    ["Auto fabric spreading","−0.529","6.8","7.6","9.3","5.2","4.9–11.2"],["Buttonholing/bartacking","−0.498","7.0","7.8","9.6","5.4","5.0–11.6"],
    ["RFID tagging & packing","−0.392","7.8","8.7","10.6","6.0","5.7–12.8"],["Computerised knitting","−0.187","9.6","10.7","13.0","7.3","6.7–16.4"],
    ["CNC fabric cutting","−0.100","10.5","11.7","14.2","8.0","7.3–17.9"],["CAD marker making","−0.098","10.5","11.7","14.3","8.0","7.5–17.5"],
    ["Trimming & pressing","−0.079","10.7","11.9","14.5","8.2","7.5–18.1"],["Pocket welting/hemming","−0.026","11.3","12.6","15.3","8.6","7.7–19.5"],
    ["Laser denim washing","+0.282","15.3","17.1","20.9","11.7","10.3–27.1"],["AI vision quality check","+0.790","25.5","28.4","34.7","19.5","16.1–47.8"],
    ["Multi-panel 3D sewing","+1.186","37.9","42.2","51.5","28.9","21.9–77.8"],["Custom draping & repair","+1.687","62.5","69.6","85.0","47.8","34.5–134.4"]],[2300,900,1100,1100,1100,1200,1300],17) + \
    p("Note: Utilisation is 2,600 hours a year except in the last column. The last column varies finance, utilisation, slopes and scores together at the 2026 wage. All values depend on the assumed scores and slopes.", "note")
B[176] = p("At the proposed 2026 wage, a spreading machine pays for itself if it replaces about seven workers. An inspection system would have to replace about 25, and a machine for multi-panel sewing about 38. The rise in the entry wage from BDT 12,500 to 17,000 lowers every break-even crew by 26%. The order of tasks does not depend on wages, finance or the premium; it follows from the scores and slopes.")
B[177] = p("6.3 Published Crew Sizes and Parity", "h2")
B[178] = p("Table 7 sets the break-even crews against every published figure we found for the number of workers replaced. Six of the 12 tasks have at least one. There is none for buttonholing, RFID packing, trimming and pressing, AI inspection, multi-panel sewing or custom draping, so we draw no conclusion about whether those tasks have reached parity.") + \
    p("Table 7: Published Crews Against the Break-Even Crew at the 2026 Wage", "cap") + \
    table([["Task","Workers replaced","Basis","Source and evidence","Break-even, *r* = 0 / 4%","Result, *r* = 0","Result, *r* = 4%"],
    ["Fabric spreading","6","Headcount","BRAC University & BLF (2025); one factory: 7 to 1","6.8 / 7.6","Short","Short"],
    ["Fabric spreading","7–10","Headcount","Behtarin et al. (2020); about 200 respondents: 10–12 to 2–3","6.8 / 7.6","Past parity","Both sides"],
    ["CAD marker making","8–11","Headcount","Behtarin et al. (2020); 10–12 to 1–2","10.5 / 11.7","Both sides","Short"],
    ["Knitting","4–8","Headcount","Islam (2018); two interviews","9.6 / 10.7","Short","Short"],
    ["CNC cutting","7–10","Headcount","BIDS, in Apparel Resources (2025); 51 firms: 10–12 to 2–3","10.5 / 11.7","Short","Short"],
    ["CNC cutting","13–28","Equal output","Same; 4,000–5,000 to 8,000–10,000 pieces a day","10.5 / 11.7","Past parity","Past parity"],
    ["Pocket welting","4","Headcount","BRAC University & BLF (2025); one factory: 7 to 3","11.3 / 12.6","Short","Short"],
    ["Pocket welting","over 16.5","Equal output","Mirdha (2022); vendor claim: 350 pockets against under 100 by five workers","11.3 / 12.6","Past parity","Past parity"],
    ["Laser washing","12–15","Headcount","Mirdha (2022); vendor claim","15.3 / 17.1","Short","Short"]],[1250,850,950,2900,1150,950,950],16,(0,3)) + \
    p("Note: “Both sides” means that the published range contains the break-even crew. The output-adjusted cutting range combines the ends of the published ranges (10 × 8,000 ÷ 5,000 − 3 and 12 × 10,000 ÷ 4,000 − 2). The BIDS comparison is with the 1980s and 1990s, and today's cutting room uses several machines, so it overstates what one station replaces. The pocket figure assumes one operator per machine.", "note")
B[179] = ''
B[180] = p("Three results follow. First, on headcount alone, most published cases fall short of break-even. With no finance charge only spreading, in one of its two sources, has its whole range above break-even, and at 4% it no longer does. Second, the answer turns on output. Pocket welting falls short on headcount and passes at equal output, though on one vendor's claim. Cutting also passes at equal output, but that figure covers a cutting room with several machines. If the room counts as two stations, the lower half of the range falls short. Third, sources disagree about the same task: spreading replaces six workers in one factory and seven to ten in a survey, on either side of the break-even crew. Published evidence is therefore compatible with cost parity in the cutting room and does not establish it. The two interviews on knitting point away from parity.")
B[183] = p("**Figure 2: Break-even and published crews.** Black and red marks show the break-even crew without and with a 4% real cost of capital; grey bars show the 5–95% sensitivity range. Circles show published figures. A task is past parity when the published crew lies to the right of the break-even mark. Tasks without circles have no published crew.", "fig") + \
    p("**Finance and utilisation.** The reference case charges nothing for finance, which is generous to automation. Average lending rates of nearly 12% and inflation between 8% and 9% imply a real rate of roughly 3–4% before any risk premium. Table 8 gives the factor by which each combination multiplies every break-even crew in the *r* = 0 column of Table 6. Running machines 25% longer more than offsets a 4% rate. A machine that stands idle a quarter of the time needs a crew 23% larger even with free finance.") + \
    p("Table 8: Multiplier on the Break-Even Crew by Cost of Capital and Utilisation", "cap") + \
    table([["Real cost of capital","*u* = 0.75","*u* = 1.00","*u* = 1.25","*u* = 1.50"],["0%","1.23","**1.00**","0.86","0.77"],["4%","1.38","1.11","0.95","0.85"],["8%","1.54","1.24","1.05","0.93"],["12%","1.71","1.37","1.16","1.02"]],[2400,1500,1500,1500,1500]) + \
    p("Note: Bold marks the reference case. *u* = 1 is 2,600 hours a year.", "note")
B[186] = p("**Figure 3: The cost premium and changes in the break-even crew.** Top: assumed components of the USD 2.31 premium. Bottom: effect of each change on the break-even crew of every task, taken one at a time from the 2026 reference case.", "fig")
B[188] = p("6.4 How the Model Compares with Published Evidence", "h2")
B[189] = p("**Adoption.** Proposition 3 implies that tasks with a lower index are automated first. Table 9 lists the published adoption figures we found. They cover broad stages or three of the 12 tasks, and they do not measure the same thing.")
B[190] = p("Table 9: Published Adoption Figures", "cap")
B[192] = table([["Stage or technology","Index","Published figure","What it measures","Source"],
    ["Design (marker making)","−0.098","27%","Firms beyond basic technology","Gu et al. (2021), survey 2019–20"],["Cutting (spreading, cutting)","−0.315","15%","Firms beyond basic technology","Gu et al. (2021)"],
    ["Finishing and ironing (trimming, washing)","+0.101","7%","Firms beyond basic technology","Gu et al. (2021)"],["Sewing (three tasks)","+0.221","89%; 9%","Firms beyond basic technology; firms using automated sewing","Gu et al. (2021)"],
    ["RFID or barcode tracking","−0.392","26% (woven 35%)","Factories using it","iFactory (2026), vendor"],["Automated cutting","−0.100","32% (woven 45%)","Factories using it","iFactory (2026), vendor"],
    ["AI quality inspection","+0.790","12% (woven 15%)","Factories using it","iFactory (2026), vendor"]],[2300,800,1500,2400,2200],16,(0,3,4)) + \
    p("Note: Index is the mean $R_i$ of the tasks named. Figures for design, cutting and finishing are 100% less the share using basic technology, read from the bars of Figure 2-5 in Gu et al. (2021), and are accurate to about one percentage point. Most sewing beyond basic technology is semi-automated.", "note") + \
    p("The World Bank figures do not follow the model's order. The index puts cutting ahead of design, but fewer firms had moved beyond basic technology in cutting (15%) than in design (27%). Finishing comes after both, as predicted. Sewing has the highest index of the four stages and by far the highest share beyond basic technology, mainly because semi-automated machines count. Automated sewing alone was used by 9% of firms, still above the 7% for finishing. In the vendor's figures AI inspection comes last, as predicted, but cutting is ahead of RFID, which is not. With so few figures no statistical test is meaningful. We also found two much higher claims on secondary news pages. We could not trace them to the original studies, so we do not use them.") + \
    p("**The sign of skill.** Condition (3) requires adoption to fall with skill once intensity and complexity are held fixed. An earlier version fitted this relation to our own estimates of adoption for the 12 tasks and found a positive coefficient on skill (+0.274; +0.217 when refitted), which contradicts Equation (6). Those estimates have been withdrawn, and the published figures are too few to repeat the test. That result is not evidence either way, because the outcome was our own estimate. The role of skill is untested here.")
B[193] = p("**Fall in workers per line.** BRAC University and BLF (2025) report the fall in workers per line in four stages. Figure 4 plots it against the unweighted mean index of the tasks in each stage. The ordering agrees exactly with workers' reports: cutting (48.35%), knitting (44.24%), finishing (34.85%), sewing (26.57%). With four stages, a perfect ordering has a one-sided exact *p* of 0.042 and a two-sided *p* of 0.083. Two cautions apply. Managers in the same study put knitting (36%) above cutting (33%), and against their figures the rank correlation falls to −0.80. If finishing is taken as trimming and packing without washing, the correlations are −0.80 and −0.40. The published figures were also available when we set the scores. We read this as weak support for the order of stages.") + \
    'FIG:4' + p("**Figure 4: Stage index and published fall in workers per line.** Source for the vertical axis: BRAC University and BLF (2025). Finishing is the mean of trimming and pressing and laser washing.", "fig")
B[194] = p("6.5 Potential Employment Exposure by Section and Gender", "h2")
B[195] = p("We define **potential employment exposure** as employment in tasks whose modelled automation cost is below the modelled manual cost. It is not a forecast of displacement. No source reports employment by task, so exposure can be placed only within sections. Table 10 combines the section mix of the 429 workers surveyed by BRAC University and BLF (2025), published female shares by process, and the evidence of Table 7.")
B[196] = p("Table 10: Section Workforce and Evidence on Parity (3.0 Million Workers in Export Factories)", "cap")
B[198] = table([["Section","Share of surveyed workers","Workers (M)","Female share","Women (M)","Evidence on parity in 2026"],
    ["Sewing","77.39%","2.32","64.57%","1.50","Pocket welting: sources conflict. Buttonholing: low break-even crew (7.0), no published crew. Multi-panel sewing: break-even crew of 38"],
    ["Cutting","11.66%","0.35","26.02%","0.09","Spreading and marker making near parity; cutting past parity only when a whole cutting room counts as one station"],
    ["Knitting","6.06%","0.18","15.88%","0.03","Short of parity in both interviews"],
    ["Finishing","4.90%","0.15","52.19%","0.08","Laser washing short of parity; trimming and packing have no published crew"]],[1100,1200,900,1000,900,3900],16,(0,5))
B[199] = p("Note: Section shares describe a sample that was not designed to measure them. The worker numbers are therefore indicative. Female shares are from ETI & GIZ (2023). The base is the mapped export factories (BRAC CED, 2024b).", "note")
B[200] = p("We do not report a total. An earlier version gave 1.55 million exposed workers, 0.62 million of them women. That figure rested on our own estimates of crew size and task employment, and published data do not support it. What they support is narrower. The section with the most evidence of near-parity is cutting, with about 0.35 million workers, roughly a quarter of them women. Most women work in sewing, where one task (pocket welting) has conflicting evidence and another (buttonholing) has a low break-even crew and no evidence at all. How far women are exposed therefore depends on facts that nobody has published: how many people do these sewing operations and how many each machine replaces.")
B[202] = 'FIG:5'
B[203] = p("**Figure 5: Workers and women by section.** Section mix of the workers surveyed by BRAC University and BLF (2025), applied to 3.0 million workers, with female shares from ETI and GIZ (2023).", "fig")
B[206] = p("**Which inputs matter.** Varying finance, utilisation, slopes and scores together changes a typical break-even crew by a factor of more than two between the 5th and 95th percentiles (Table 6). Published crews span a similar or wider range for the same task: 7 to 28 for cutting and 4 to over 16.5 for pocket welting. Output-adjusted crews are past parity in most draws: 70% for the lowest cutting figure and 86% for pocket welting. The headcount figure for pocket welting is past parity in none, and the higher knitting figure in 17%.") + \
    p("**Noisy decisions.** Proposition 1 has practical force. Take the six tasks with published crews. At the lowest published crews no task is at parity, so case (iii) applies and any noise raises expected cost. At the highest headcounts, spreading and marker making are past parity and case (ii) applies, with a bound of $\\bar{σ}$ = 0.97. With output-adjusted crews for cutting and pocket welting, the lower values still give case (ii), with a bound of 1.69. Only the upper values give case (i), in which noise never removes the saving, and they include the cutting-room figure that overstates a single station. A factory that also considered inspection, multi-panel sewing and draping, which are far from parity, would be less likely to face case (i).")
B[211] = p("In the calibrated model, complexity is the main barrier to automation: handling limp fabric, aligning seams in three dimensions and coping with frequent style changes. Multi-panel sewing and custom draping need break-even crews several times larger than any published figure. Intense, simple tasks need the smallest crews. Workers' reports of the fall in workers per line fit this order of stages, managers' reports fit it less well, and World Bank adoption figures do not fit it. We regard the order of tasks as a hypothesis, and the role of skill as untested.")
B[213] = p("On the assumed components, leaving out Bangladesh-specific costs would lower every break-even crew by 24%. At that level every headcount figure for spreading would be past parity, that for marker making would be past it except at its lowest value, and those for cutting and knitting would lie on both sides. Duties on machinery and parts make up USD 1.00 of the USD 2.31. These costs may slow the replacement of workers, and may also hold back productivity. A 4% real cost of capital works in the same direction and raises every break-even crew by 11%.")
B[215] = p("ETI and GIZ (2023) report that about 86% of women enter factories as helpers and that only 1% leave as supervisors. BRAC University and BLF (2025) find that most of the workers no longer needed after new machines arrive are helpers. Cutting and knitting, the sections with the largest published falls in workers per line, employ few women. Sewing has the smallest fall and employs most of them. Because it is so large, even a small change there would affect more women than a large change in cutting.")
B[217] = p("The paper has seven main limitations.") + \
    p("**1. Assumed scores and slopes.** The task scores, cost slopes, benchmark task and the amounts of the cost components are calibration assumptions. No source reports them. No second rater scored the tasks, so we cannot report inter-rater agreement.", "item") + \
    p("**2. Thin crew data.** Published crews exist for six tasks. They come from single factories, interviews, a survey cut short by the pandemic, press reports of studies and vendors' claims. Most do not state output.", "item") + \
    p("**3. No task-level employment.** Section shares come from a sample of 429 workers and cannot be broken down by task, so no total exposure is given.", "item") + \
    p("**4. Few adoption figures.** The official figures date from 2019–20 and cover broad stages. The more recent ones come from a vendor whose source we could not confirm.", "item") + \
    p("**5. Provisional wage.** The 2026 results depend on a draft wage recommendation that may change.", "item") + \
    p("**6. Vendor sources.** Capital cost, diesel cost and some crew sizes rest on vendors' statements, which have a commercial interest in the comparison.", "item") + \
    p("**7. Scope.** The model covers cost only. It leaves out buyers' requirements, product quality, changes in demand, redeployment of workers and general-equilibrium effects.", "item") + \
    p("A direct test would need, for each task in a sample of factories: machine price, life and hours run; crew size and output before and after installation; defect rates; finance terms; employment; and whether and when the task was automated. Scores should come from at least two independent raters who do not know the adoption outcomes. With those data, the cost slopes could be estimated separately from adoption, and Equation (6) could be tested as a set of restrictions.")
B[221] = p("**1. Watch the cutting room now and sewing operations next.** Published evidence of near-parity is strongest in cutting. In sewing, pocket welting and buttonholing deserve attention because many more women work there, though the evidence is weaker. Training for machine operation, quality control and supervision is a reasonable precaution in both. Between 2016 and 2022 the average share of female supervisors in factories taking part in the IFC–ILO GEAR programme rose from 10% to 18% (IFC & ILO, 2025), and ETI and GIZ (2023) report that women who receive training for automation are 12% less likely to leave.", "item")
B[222] = p("**2. Collect the missing data.** A yearly survey by the wage board, BGMEA, BKMEA or MiB covering employment, crew size and output before and after automation, machine hours and finance terms by task would settle more than further modelling can. A factory can already use Table 6 as a rule of thumb: count the workers a machine would replace at the same output and compare.", "item")
B[223] = p("**3. Consider wage, duty and finance policy together.** Table 11 shows the modelled effect of single changes from the 2026 reference case.", "item")
B[224] = p("Table 11: Modelled Effect of Single Changes on the Break-Even Crew", "cap")
B[226] = table([["Change","Change in cost","Change in every break-even crew","Example: fabric spreading"],
    ["Entry wage from BDT 12,500 to 17,000 (to reach the reference case)","+36.0% in $c_L$","−26%","9.3 → 6.8"],["Full exemption from duty and TTI","−USD 1.00/h","−10%","6.8 → 6.1"],
    ["Grid or battery supply replaces diesel","−USD 0.24/h","−2%","6.8 → 6.6"],["10% surcharge on machine purchase","+USD 0.60/h","+6%","6.8 → 7.2"],
    ["Real cost of capital of 4%","+USD 1.12/h","+11%","6.8 → 7.6"],["Utilisation 25% higher","−USD 1.34/h","−14%","6.8 → 5.9"]],[3600,1700,1900,1800]) + \
    p("Note: Cost components are assumed amounts. The battery row assumes that the replacement adds no cost of its own, which overstates its effect.", "note")
B[227] = p("The wage change outweighs any other single change in the table. A duty exemption granted at the same time would add to it. This is a reason to pair such measures with support for retraining. The table does not show that a surcharge would be good policy: it would also raise costs for exporters, and the model does not measure lost output or competitiveness.")
B[230] = p("This paper has set out the Static Cost Substitution model, a framework for comparing the cost of automated and manual execution task by task when capital is imported, power is unreliable and training is scarce. The framework yields an automation frontier in task space, an order in which tasks reach parity, and a condition under which imperfect decisions still lower cost. It can be read as a break-even crew: the number of workers a machine must replace to pay for itself.")
B[231] = p("Applied to 12 garment tasks in Bangladesh, the model puts that number at about seven for spreading and buttonholing, ten to eleven for cutting, marker making, trimming and pocket welting, and 25 or more for inspection, multi-panel sewing and draping, at the proposed 2026 wage and with no finance charge. Published crews exist for six tasks. On headcount most fall short. At equal output pocket welting passes on a vendor's claim, and cutting passes if a whole cutting room counts as one station. The published record is thus consistent with cost parity in the cutting room, does not settle it, and gives no basis for a single number of exposed jobs. The scores and slopes behind these figures are assumptions. What would settle the question is simple to state: for each task, how many people do it, how many a machine replaces, and at what output. Collecting those three facts is the next step.")
B[286] = p("The coefficients κ describe how automating one stage changes the manual cost of the next. iFactory (2026) reports that automated cutting improves fabric utilisation and saves handling time, which suggests a negative sign for cutting to sewing. No source gives values, so we do not calibrate the extension.")
B[287] = ''
B[289] = ''
B[292] = p("Table B.1 classifies each input. *Published* means that the figure appears in the cited source. *Derived* means that it is calculated from published figures and stated assumptions. *Assumed* means that it is a calibration choice of the authors and that no source reports it.")
B[293] = p("Table B.1: Input Provenance", "cap") + table([["Input","Value","Status","Source or calculation"],
    ["Factories","3,315","Published","MiB (2025)"],
    ["Workforce in export factories; wider sector","3.0 M; 4.2 M","Published","BRAC CED (2024b), reported as about 3 million; IFC & ILO (2025)"],
    ["Female share by size, district, type, process","Tables 2, 3, 10","Published","ETI & GIZ (2023); BRAC CED (2024); Matsuura & Teng (2022)"],
    ["Section mix","Table 10","Published","BRAC University & BLF (2025), sample of 429 workers"],
    ["Workers replaced, headcount","Table 7","Published; derived","Before less after, from the sources in Table 7"],
    ["Workers replaced, equal output","Table 7","Derived","Published crews and output; one operator assumed for pocket welting"],
    ["Adoption","Table 9","Published","Gu et al. (2021), bars read from a chart; iFactory (2026), vendor"],
    ["Fall in workers per line","Figure 4","Published","BRAC University & BLF (2025)"],
    ["Entry wage 2023; 2026","BDT 12,500; 17,000","Published; draft","Bangladesh Minimum Wage Board (2023); The Financial Express (2026a)"],
    ["Exchange rate","BDT 122.81/USD","Published","Textile Focus (2026)"],
    ["Real cost of capital","0–12% grid","Derived","Lending rate 11.86% (The Financial Express, 2026b) less inflation of 8.63% (BSS, 2026) gives about 3%"],
    ["Overhead multiplier; hours per month","1.40; 208","Assumed","Supervision, welfare and overtime; 26 days of 8 hours"],
    ["Labour cost per worker-hour","USD 0.93","Derived","Wage × 1.40 ÷ 208 ÷ 122.81"],
    ["Machine life; hours per year","7 years; 2,600","Assumed","18,200 hours in total"],
    ["Machine purchase component","USD 5.99/h","Assumed","Implied outlay within the range in iFactory (2026)"],
    ["Cost premium components","USD 2.31/h","Assumed","Direction from Bizmend (2026), World Bank (2025), GWTime (2026), TBS/EIB (2024); amounts allocated by the authors"],
    ["Remaining running costs","USD 2.29/h","Assumed","9.81 less capitalised components (6.71) and training, diesel and spare-parts premiums (0.81)"],
    ["Task scores *x*, *y*, *z*","Table 3","Assumed","Authors' scoring; skill informed by wage grade"],
    ["Cost slopes and intercepts; benchmark task τ⁰","Table 5; Section 3.3.2","Assumed","Calibration values"],
    ["Wage grade of each task","Table 3","Assumed","Authors' matching of tasks to the published grades"],
    ["Residual value","0","Assumed","Reference case"]],[2500,1700,1200,3700],16,(0,1,3))
B[294] = p("**Energy.** The diesel premium is (36.00 − 12.73) BDT/kWh × 20% of hours × about 6.3 kW ÷ 122.81 = USD 0.24 an hour. The 20% backup share and the load are assumed.")
B[295] = p("**Computation.** The results in Sections 6 to 8 are produced by published_analysis.py. Every published figure it uses is listed with its source in published_data.py. A test file checks the main results against hand calculations.")
B[305] = p("The task scores are printed in Table 3, and Appendix B gives the status of every input. No factory-level or survey data were collected. The analysis scripts, the published figures used and the output tables are provided in the scs_paper folder of the replication repository, https://github.com/The-Studio-of-Sadiq/SCS-Model. The repository's src/scs/data folder still holds the authors' estimates used in earlier versions. This version uses only the task names, stages, scores and wage grades from it.")
REFS_ADD.update({
 "AR": "Apparel Resources. (2025, December 26). Automation drives productivity gains in Bangladesh's garment sector, BIDS study finds. https://apparelresources.com/business-news/manufacturing/automation-drives-productivity-gains-bangladeshs-garment-sector-bids-study-finds/",
 "Beh": "Behtarin, J., Rashid, S., & Basher, S. (2020, June 24). Automation is not hurting RMG employment… yet. *The Daily Star*. https://www.thedailystar.net/opinion/news/automation-not-hurting-rmg-employment-yet-1919897",
 "Isl": "Islam, Z. (2018, May 17). Are machines taking over the jobs of female garment workers? *The Daily Star*. https://www.thedailystar.net/star-weekend/labour-rights/are-machines-taking-over-the-jobs-female-garment-workers-1577764",
 "Mir": "Mirdha, R. U. (2022, November 29). Bangladesh a hotspot for int'l tech providers. *The Daily Star*. https://www.thedailystar.net/business/economy/news/bangladesh-hotspot-intl-tech-providers-3182231"})
