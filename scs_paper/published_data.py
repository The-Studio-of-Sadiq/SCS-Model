"""Every published figure used in the analysis. Nothing here is an author estimate. Page numbers are PDF pages."""
# Net manual workers replaced by one automated station: (task_id, basis, low, high, source, kind, calculation)
CREW = [
    (1, "headcount", 8, 11, "Behtarin et al. (2020)", "Field survey, about 200 respondents", "10-12 workers before, 1-2 after"),
    (2, "headcount", 6, 6, "BRAC University & BLF (2025)", "One factory case", "7 before, 1 after"),
    (2, "headcount", 7, 10, "Behtarin et al. (2020)", "Field survey, about 200 respondents", "10-12 before, 2-3 after"),
    (3, "headcount", 4, 8, "Islam (2018)", "Two interviews", "4 (factory owner) or 8 (labour organiser) per jacquard machine"),
    (5, "headcount", 7, 10, "BIDS study in Apparel Resources (2025)", "51 firms", "10-12 before, 2-3 now"),
    (5, "equal output", 13, 28, "BIDS study in Apparel Resources (2025)", "51 firms", "4,000-5,000 pieces a day before, 8,000-10,000 now"),
    (7, "headcount", 4, 4, "BRAC University & BLF (2025)", "One factory case", "7 before, 3 after"),
    (7, "equal output", 16.5, 16.5, "Mirdha (2022)", "Vendor claim", "350 pockets against under 100 by five workers; one operator assumed"),
    (9, "headcount", 12, 15, "Mirdha (2022)", "Vendor claim", "One laser machine does the work of 12-15"),
]
# World Bank FAT survey 2019-20 (Gu et al. 2021, pp. 31-32): % of garment firms using "basic" technology, bars read from Figure 2-5.
FAT_BASIC = {"Design": 73, "Cutting": 85, "Sewing": 11, "Finishing": 93}
FAT_SEWING = {"semi-automated": 80, "automated": 9}
# iFactory (2026), a vendor page that attributes the figures to a 2025-26 BGMEA survey of 650 factories: woven, knitwear, sweater, average.
IFACTORY = {5: (45, 28, 15, 32), 6: (35, 25, 18, 26), 10: (15, 12, 8, 12)}
# BRAC University & BLF (2025), p. 31: section of the 429 workers surveyed. Not designed to measure section shares.
SECTION = {"Sewing": 77.39, "Cutting": 11.66, "Knitting": 6.06, "Finishing": 4.90}
# ETI & GIZ (2023): women as % of workers in each process.
FEMALE = {"Sewing": 64.57, "Cutting": 26.02, "Knitting": 15.88, "Finishing": 52.19}
# BRAC University & BLF (2025): fall in workers per line, workers' reports and managers' interviews.
DECLINE = {"Cutting": (48.35, 33), "Knitting": (44.24, 36), "Finishing": (34.85, 24), "Sewing": (26.57, 16)}
WORKERS_M = 3.0  # mapped export factories, BRAC CED (2024b)
