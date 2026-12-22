"""Build the response-to-reviewer letter, reusing the styles of the manuscript. Usage: build_response.py MANUSCRIPT.docx OUT.docx"""
import re, sys, zipfile
from docx_kit import p, table

src, out = sys.argv[1:3]
R = [p("Response to the Reviewer", "h1"),
 p("**Manuscript:** Mapping the Automation Frontier: A Task-Level Cost-Substitution Framework for Bangladesh's Ready-Made Garment Industry (SSRN 7765579), revised version"),
 p("We thank the reviewer for a careful and useful report. We accept its main conclusion: the earlier version presented a calibration as if it were an econometric test. The revision is reframed as an applied framework with a documented calibration. We withdrew results that we could not support, corrected Proposition 1, and added cost-of-capital, utilisation and sensitivity analysis. Several headline numbers are now ranges."),
 p("Summary of changes", "h2"),
 table([["","Point","Outcome"],["A","Sign of the skill effect","Accepted. Reported as a contradiction of the model; claim withdrawn"],["B","The 36 observations","Accepted. The 36-cell analysis is withdrawn; the 12 task records are printed in full"],
  ["C","Circular OLS","Accepted. Regressions, *p*-values and *R*² removed; parameters labelled as calibration values"],["D","Exposure is not displacement","Accepted. Renamed, with both workforce bases and ranges"],
  ["E","Legal status of the wage","Accepted. Verified and described as a draft"],["F","Sources and task-level numbers","Accepted. The adoption rates are our own estimates and are now described as such; every input is labelled"],
  ["G","Proposition 1","Accepted. Restated with necessary and sufficient conditions, and proved"],["H","Cost accounting","Accepted. Capital recovery, utilisation, residual value and a common output unit added"]],[500,3000,5500],18,(1,2)),
 p("A. The sign of the skill coefficient", "h2"),
 p("The reviewer is right that Equation (6) requires a negative coefficient on skill and that the earlier Table 6 reported a positive one. We refitted the relation on the 12 tasks. The conditional coefficient is +0.217 (standard error 0.096, *p* = 0.054). It is positive in all 12 leave-one-out fits, and the single-index restriction implied by the model is rejected (*F*(2, 8) = 9.16, *p* = 0.009). Skill on its own is negatively associated with adoption; the sign reverses because skill and complexity are correlated at 0.86. Section 6.4 now says that the benchmarks contradict the skill component of the RBTC condition. It names two omitted mechanisms and the data that would test each. We did not add either term, because with 12 assigned observations it would only fit the anomaly. The abstract, discussion and conclusion no longer claim that the condition is confirmed."),
 p("B. The 36 observations", "h2"),
 p("Crossing 12 tasks with three assumed size multipliers does not give 36 independent observations. The stratum coefficients in the earlier Table 5 (−0.157 and −0.314) are close to the logs of the multipliers (−0.166 and −0.316). We withdrew every result based on the 36 cells, including the AUC of 0.99 and the 94.4% classification rate. Table 3 prints the complete dataset of 12 rows. Table B.1 classifies every input as published, derived or assigned."),
 p("C. Circularity of the cost regressions", "h2"),
 p("We cannot show that the cost inputs were independent of the task scores, so the regressions are withdrawn. Table 5 lists the slopes as calibration values, without standard errors. In place of confidence intervals for δ₁ − η₁ and δ₂ − η₂, which would have no sampling basis, we report how far each automation slope would have to fall for the condition to fail (85% and 66%). A partial check on the labour slopes against proposed grade wages supports intensity and skill, but not the sign of complexity. We say that the automation slopes cannot be checked with any source we found."),
 p("D. Exposure and displacement", "h2"),
 p("The outcome is now “potential employment exposure” and is defined in Section 6.5 as employment in tasks with a modelled cost advantage for automation. We state that it is not a forecast of job losses. Table 9 reports it on both the 4.2 million and 3.0 million bases, with assigned and with published female shares. The 2031 result is labelled a conditional scenario and has a range of 1.27 to 2.93 million workers."),
 p("E. The 2026 wage", "h2"),
 p("We checked this. The Financial Express of 12 December 2026 reports a gazette of draft recommendations open to objections for 14 days, and we found no final notification as of 23 December 2026. The paper now calls BDT 17,000 a proposed wage throughout and lists this as a limitation."),
 p("F. Sources for the task-level numbers", "h2"),
 p("We re-read the cited sources. The iFactory page reports seven broad technologies, not our 12 tasks, and does not contain the 12 adoption rates. Those rates are our own estimates, and attributing them to published sources was an error. The BLF report covers 429 workers and gives workers-per-line changes for four stages. MiB gives factory counts, and does not give employment by task. The paper now says so (Sections 4.3 and 5.2) and treats the adoption rates, task-level female shares, workforce shares and scores as assigned. The 10.5-worker crew size was attributed to BLF and TBS in error: neither gives it, and the two station-level cases in BLF are smaller. Two further statements were removed because we could not verify them or because the source measured something else, including the “high-tech intensity” comparison with China."),
 p("G. Proposition 1", "h2"),
 p("The reviewer's condition is correct. Part (1b) now shows that the expected saving falls strictly as decision noise rises. If automating every task would cost more than manual production, there is a unique noise bound above which expected cost exceeds the all-manual cost. This matters in our calibration: the bound is 0.78 and the noise implied by the benchmarks is 0.95, so expected cost would be 3.0% *higher*. We also corrected Proposition 2, which had claimed a positive parity date for every task. This fails for tasks already past parity at the start. Proposition 3 is now limited to tasks that have such a date and is described as an implication of the RBTC condition, not a proof of it."),
 p("H. Cost accounting", "h2"),
 p("Equation (1a) now contains a capital recovery factor, utilisation (which covers idle time and downtime) and residual value. Costs are compared per hour of standard output, so machine speed and defects enter through the crew size. The effect is large: a real cost of capital of 4% cuts the tasks below the frontier from six to three (Table 6), and with a crew of six, none remain. We state that the reference case is generous to automation."),
 p("Other points", "h2"),
 p("• **Figures.** All figures were redrawn at full width. Figures 2 and 5 show sensitivity ranges. Figure 3 has two large panels. Figure 4 is new.", "item"),
 p("• **Tables.** The former Table 6 is replaced by Table 7, which states the outcome, weighting and method; no adoption threshold is used.", "item"),
 p("• **Uncertainty and validation.** We added a joint sensitivity analysis with 20,000 draws, leave-one-task-out errors, and a comparison with published stage-level declines. The comparison has four stages (two-sided *p* = 0.083), and we call it weak support. A true out-of-sample test is not possible with the data available, and we list what one would need.", "item"),
 p("• **Coupling.** On re-computation, coupling changes no decision. The earlier statement that it did has been corrected.", "item"),
 p("• **References.** We added entries for IFC and ILO (2025), MiB (2025), BRAC CED (2024b), BSS (2026) and The Financial Express (2026a, 2026b), and removed nine entries that are no longer cited, including LightCastle (2023), which the text had cited as 2024.", "item"),
 p("• **Data availability.** The statement now describes exactly what the repository holds, including that its 36-cell file is a reconstruction and not original data.", "item"),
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
