"""Build the response-to-reviewer letter, reusing the styles of the manuscript. Usage: build_response.py MANUSCRIPT.docx OUT.docx"""
import re, sys, zipfile
from docx_kit import p, table

src, out = sys.argv[1:3]
R = [p("Response to the Reviewer", "h1"),
 p("**Manuscript:** Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry (SSRN 7765579), revised version"),
 p("We thank the reviewer for a careful and useful report. We accept its main conclusion: the earlier version presented a calibration as if it were an econometric test. While tracing sources we also found that four sets of task-level numbers were our own estimates: adoption rates, workforce shares, female shares and crew size. The earlier version attributed some of them to published sources, which was an error. We have removed all four and use published figures instead, leaving a blank where none exists. The earlier headline results depended on those estimates and are withdrawn. The main result is now a break-even crew size for each task, compared with published crews."),
 p("Summary of changes", "h2"),
 table([["","Point","Outcome"],["A","Sign of the skill effect","Accepted. Contradiction acknowledged; the test is withdrawn with the estimates behind it, and the role of skill is reported as untested"],["B","The 36 observations","Accepted. The 36-cell analysis is withdrawn"],
  ["C","Circular OLS","Accepted. Regressions, *p*-values and *R*² removed; parameters labelled as calibration values"],["D","Exposure is not displacement","Accepted. Renamed; no total is reported, because no source gives employment by task"],
  ["E","Legal status of the wage","Accepted. Verified and described as a draft"],["F","Sources and task-level numbers","Accepted. Our estimates are replaced with published figures; every input is labelled"],
  ["G","Proposition 1","Accepted. Restated with necessary and sufficient conditions, and proved"],["H","Cost accounting","Accepted. Capital recovery, utilisation, residual value and a common output unit added"]],[500,3000,5500],18,(1,2)),
 p("A. The sign of the skill coefficient", "h2"),
 p("The reviewer is right that Equation (6) requires a negative coefficient on skill and that the earlier Table 6 reported a positive one. We refitted the relation on the 12 tasks and the sign stayed positive (+0.217, standard error 0.096), including in all 12 leave-one-out fits. The outcome in that regression was our own estimate of adoption, so it is not evidence either way, and it has been withdrawn. The published adoption figures cover four broad stages and three technologies, too few to repeat the test. Section 6.4 reports the contradictory sign, explains why the test was dropped, and states that the role of skill is untested. We no longer claim that the RBTC condition is confirmed."),
 p("B. The 36 observations", "h2"),
 p("Crossing 12 tasks with three assumed size multipliers does not give 36 independent observations. The stratum coefficients in the earlier Table 5 (−0.157 and −0.314) are close to the logs of the multipliers (−0.166 and −0.316). We withdrew every result based on the 36 cells, including the AUC of 0.99 and the 94.4% classification rate. The size multipliers are gone too, since no source reports them."),
 p("C. Circularity of the cost regressions", "h2"),
 p("We cannot show that the cost inputs were independent of the task scores, so the regressions are withdrawn. Table 5 lists the slopes as calibration values, without standard errors. In place of confidence intervals for δ₁ − η₁ and δ₂ − η₂, which would have no sampling basis, we report how far each automation slope would have to fall for the condition to fail (85% and 66%). A partial check on the labour slopes against proposed grade wages agrees on intensity and skill, but not on the sign of complexity. The agreement on skill is partly built in, because wage grades informed the skill scores. The scores and slopes remain assumptions, because we found no source for them."),
 p("D. Exposure and displacement", "h2"),
 p("The outcome is now “potential employment exposure” and is defined in Section 6.5. We no longer report the earlier totals (1.55 million workers, 0.62 million women), because they rested on our estimates of crew size and task employment. Table 10 gives published workforce and female shares by section, on the 3.0 million base, beside the evidence on parity for the tasks in each section. The 2031 scenario is withdrawn because its growth rates were assumed."),
 p("E. The 2026 wage", "h2"),
 p("We checked this. The Financial Express of 12 December 2026 reports a gazette of draft recommendations open to objections for 14 days, and we found no final notification as of 23 December 2026. The paper now calls BDT 17,000 a proposed wage throughout and lists this as a limitation."),
 p("F. Sources for the task-level numbers", "h2"),
 p("We searched for published replacements for each estimate. For adoption, the World Bank's 2019–20 survey (Gu et al., 2021) covers four stages, and a vendor page covers three of our tasks and attributes its figures to a BGMEA survey that we could not confirm. The World Bank figures do not follow the order the model predicts, and Section 6.4 says so. For crew size, we found figures for six tasks (Table 7); the earlier value of 10.5 had been attributed to BLF and TBS in error. For employment, we found a section mix from one survey and none by task. Table B.1 classifies every input as published, derived or assumed."),
 p("G. Proposition 1", "h2"),
 p("The reviewer's condition is correct. Part (1b) now shows that the expected saving falls strictly as decision noise rises. If automating every task would cost more than manual production, there is a unique noise bound above which expected cost exceeds the all-manual cost. Section 6.6 shows that all three cases of the proposition can arise within the range of published crew sizes. We also corrected Proposition 2, which had claimed a positive parity date for every task. This fails for tasks already past parity at the start. Proposition 3 is now limited to tasks that have such a date and is described as an implication of the RBTC condition, not a proof of it."),
 p("H. Cost accounting", "h2"),
 p("Equation (1a) now contains a capital recovery factor, utilisation (which covers idle time and downtime) and residual value (set to zero in the reference case). Costs are compared per hour of standard output, so machine speed and defects enter through the crew size. A real cost of capital of 4% raises every break-even crew by 11%, and utilisation 25% below the reference raises it by 23% (Table 8). The output unit matters: pocket welting falls short of parity on headcount and passes it at equal output, on a vendor's claim (Table 7)."),
 p("Other points", "h2"),
 p("• **Figures.** All figures were redrawn at full width. Figure 2 shows break-even crews with sensitivity ranges beside the published crews.", "item"),
 p("• **Tables.** The former Table 6 is withdrawn. Table 9 lists published adoption figures and states what each one measures.", "item"),
 p("• **Uncertainty and validation.** Break-even crews have ranges from 20,000 joint draws. A comparison with published stage-level declines covers four stages (two-sided *p* = 0.083), and we call it weak support. A true out-of-sample test is not possible with the data available, and we list what one would need.", "item"),
 p("• **Coupling.** No source gives coupling coefficients, so the extension is kept as theory and is not calibrated. The earlier statement that coupling changed decisions is withdrawn.", "item"),
 p("• **References.** We corrected the title and authors of Gu et al. (2021), added the sources used for crew sizes, wages, inflation and lending rates, and removed nine entries that are no longer cited, including LightCastle (2023), which the text had cited as 2024.", "item"),
 p("• **Data availability.** The statement describes what the repository holds, including that it still contains the estimates used in earlier versions.", "item"),
 p("• **Scope.** As advised, we added no new propositions or tasks.", "item")]
z = zipfile.ZipFile(src)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as o:
    for n in z.namelist():
        d = z.read(n)
        if n.startswith('word/media/'): continue
        if n == 'word/_rels/document.xml.rels':
            d = re.sub(r'<Relationship [^>]*?/(?:image|hyperlink)"[^>]*?/>', '', d.decode('utf8')).encode('utf8')
        if n == 'word/document.xml':
            x = d.decode('utf8')
            d = (x[:x.index('<w:body>') + 8] + ''.join(R) + x[x.rindex('<w:sectPr'):]).encode('utf8')
        o.writestr(n, d)
