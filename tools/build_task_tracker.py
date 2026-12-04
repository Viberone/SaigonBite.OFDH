"""Build TeamF6_Demo_Task_Tracker.xlsx: who does which job for the Part 2 demo and its hand-in.

Sheets: Tasks (the list), Summary (counts per person, status and area, with a chart), Demo run-through (who drives each step),
Lists (drop-down values). Re-running this script writes a NEW blank-status copy, so edit the Excel file itself once you start using it.
Usage:  python tools/build_task_tracker.py     (from the Part2 folder)
AI-assisted draft (Claude); the tasks are taken from the state of the project, the owners follow the use case ownership.
"""
from pathlib import Path

from openpyxl import Workbook
from openpyxl.chart import BarChart, Reference
from openpyxl.formatting.rule import FormulaRule
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from openpyxl.utils import get_column_letter
from openpyxl.worksheet.datavalidation import DataValidation
from openpyxl.worksheet.table import Table, TableStyleInfo

OUT = Path(__file__).resolve().parent.parent / "TeamF6_Demo_Task_Tracker.xlsx"

NAVY, BLUE, ORANGE, INK, GREY = "0B3D73", "1D5FA8", "E8590C", "1F2937", "5B6472"
DUC, MINH, BOTH = "Duc (523C0007)", "Minh (523C0001)", "Both"
STATUS = ["To do", "In progress", "Blocked", "Done"]
PRIORITY = ["High", "Medium", "Low"]
LAST = 300      # formulas and drop-downs cover rows up to here, so you can add tasks below the list

# area, task, use case, owner, priority, status, note
TASKS = [
    # ---------------------------------------------------------------- the demo application (already built)
    ("Demo app", "UC03 Place an Order: hub list, busy-hub refusal, order form, full price, confirm, receipt, cancel", "UC03", DUC, "High", "Done", "OrderController, Order, PriceCalculator, OrderDAO"),
    ("Demo app", "UC15 Manage Vouchers: create, edit, activate, deactivate, delete (full CRUD)", "UC15", DUC, "High", "Done", "VoucherController, Voucher, VoucherDAO"),
    ("Demo app", "UC10 Deliver an Order: take, pick up, deliver with exact cash, report failure", "UC10", MINH, "High", "Done", "DeliveryController, Delivery, DeliveryDAO"),
    ("Demo app", "UC16 Produce Management Reports: sales, workload, delivery performance, best sellers", "UC16", MINH, "High", "Done", "ReportController, ReportDAO"),
    ("Demo app", "Supporting screens: kitchen board, item availability, menu, user picker", "UC07-09", BOTH, "Medium", "Done", "needed to run an order end to end"),
    ("Demo app", "Database schema, seed data and reset option", "All", BOTH, "High", "Done", "schema.sql, seed.sql, --Database:Reset=true"),
    ("Demo app", "39 automated tests, all passing (including the integration test)", "All", BOTH, "High", "Done", "dotnet test"),
    # ---------------------------------------------------------------- understand your own code (each must explain it)
    ("Understand the code", "Run the app on your own laptop and click through your own use cases", "UC03, UC15", DUC, "High", "To do", "dotnet run --project src/SaigonBite.Web --urls http://localhost:5080"),
    ("Understand the code", "Run the app on your own laptop and click through your own use cases", "UC10, UC16", MINH, "High", "To do", ""),
    ("Understand the code", "Run dotnet test on your own laptop and read your own tests (TC-03, TC-15)", "UC03, UC15", DUC, "High", "To do", "expect 39 passed"),
    ("Understand the code", "Run dotnet test on your own laptop and read your own tests (TC-10, TC-16)", "UC10, UC16", MINH, "High", "To do", ""),
    ("Understand the code", "Be able to explain every method of your own use cases without notes", "UC03, UC15", DUC, "High", "To do", "see TeamF6_Presentation_QA_Prep.md"),
    ("Understand the code", "Be able to explain every method of your own use cases without notes", "UC10, UC16", MINH, "High", "To do", ""),
    ("Understand the code", "Cross-review: read the other student's use cases and ask 3 questions", "UC10, UC16", DUC, "Medium", "To do", "the lecturer may ask either of you"),
    ("Understand the code", "Cross-review: read the other student's use cases and ask 3 questions", "UC03, UC15", MINH, "Medium", "To do", ""),
    # ---------------------------------------------------------------- GitHub
    ("GitHub", "Create the repository and push the Part2 folder", "All", MINH, "High", "To do", "technical lead keeps the repository"),
    ("GitHub", "More than 10 meaningful commits on your own use cases (commit your own work)", "UC03, UC15", DUC, "High", "To do", "evidence for the Contribution Factor"),
    ("GitHub", "More than 10 meaningful commits on your own use cases (commit your own work)", "UC10, UC16", MINH, "High", "To do", ""),
    ("GitHub", "Create the tagged release v1.0-part2", "All", MINH, "High", "To do", "after the last commit"),
    ("GitHub", "Paste the repository link into Readme.txt and section 5.2 of the report", "All", MINH, "High", "To do", "replace <add link> and <team repository URL>"),
    # ---------------------------------------------------------------- Figma
    ("Figma", "Import the HTML mock-ups of UC03 and UC15 (11 screens) and add the sketch and wireframe pictures", "UC03, UC15", DUC, "High", "To do", "docs/figma/uc03.html, uc15.html; docs/ui-progression/"),
    ("Figma", "Import the HTML mock-ups of UC10 and UC16 (4 screens) and add the sketch and wireframe pictures", "UC10, UC16", MINH, "High", "To do", "docs/figma/uc10.html, uc16.html"),
    ("Figma", "Add Figma prototype links between the screens of your own use cases", "UC03, UC15", DUC, "Medium", "To do", "hub card, form, price, receipt"),
    ("Figma", "Add Figma prototype links between the screens of your own use cases", "UC10, UC16", MINH, "Medium", "To do", "shipper board to confirm delivery"),
    ("Figma", "Paste the Figma link into Readme.txt and section 4.3.3 of the report", "All", DUC, "High", "To do", "marker: [Team: add the Figma link here.]"),
    # ---------------------------------------------------------------- the report (final checks)
    ("Report", "Replace the estimated iteration dates and statuses with the real ones (Gantt chart, section 1.3)", "All", DUC, "High", "To do", "the dates in the report are estimates"),
    ("Report", "Add the lecturer's real feedback on Part 1 to the approval record (section 1.1)", "All", DUC, "Medium", "To do", "placeholder row at the end of the table"),
    ("Report", "Check the cover: version, date and file name", "All", DUC, "Medium", "To do", "the date 23 November 2026 is a guess"),
    ("Report", "Fill the [Team: list your edits] cells of the AI usage log (Appendix 5)", "All", DUC, "High", "To do", "3 rows; say what you really changed"),
    ("Report", "Read your own use case sections (2.2, III) and check every figure against the code", "UC03, UC15", DUC, "High", "To do", "sections 2.2.1-2.2.2, 3.1-3.2"),
    ("Report", "Read your own use case sections (2.2, III) and check every figure against the code", "UC10, UC16", MINH, "High", "To do", "sections 2.2.3-2.2.4, 3.3-3.4"),
    ("Report", "Both members sign the Contribution Statement (Appendix 4)", "All", BOTH, "High", "To do", "one page, signed by all"),
    ("Report", "Export the final PDF with bookmarks and check the file name", "All", MINH, "High", "To do", "TeamF6_BRS_SRS_for_SaigonBite.pdf"),
    # ---------------------------------------------------------------- the other course files
    ("Course files", "Fill the Team Workbook sheets: Team and Use Cases, Client Q&A, Assumption Log, Iteration Plan, Backlog and Risks", "All", DUC, "High", "To do", "RAD_Sem01_2627_Team_Workbook_Template.xlsx"),
    ("Course files", "Fill the Team Workbook sheets: Requirements, Events, CRUD Check, Test Cases, Contribution, AI Usage Log", "All", MINH, "High", "To do", "copy from the report; keep it identical"),
    ("Course files", "Fill the self-assessment in the Marking Sheet (each student marks honestly) and the checklist", "All", BOTH, "High", "To do", "RAD_Sem01_2627_MarkingSheet.xlsx"),
    ("Course files", "Write the Readme.txt links: GitHub, Figma, video", "All", MINH, "Medium", "To do", "Part2/Readme.txt"),
    ("Course files", "Check the hand-in list: report PDF, Readme.txt, workbook, marking sheet, AI log, contribution statement", "All", BOTH, "High", "To do", "requirements section 6"),
    # ---------------------------------------------------------------- demo rehearsal
    ("Demo rehearsal", "Rehearse the demo run-through (see the Demo run-through sheet) once together", "All", BOTH, "High", "To do", "about 5 minutes"),
    ("Demo rehearsal", "Reset the demo data before recording or presenting", "All", MINH, "Medium", "To do", "--Database:Reset=true"),
]

# step, driver, who explains, what to do, what the audience should see, use case
STEPS = [
    ("0", MINH, MINH, "Before starting: run dotnet test, then start the app with --Database:Reset=true and open http://localhost:5080", "39 tests pass; the user picker page opens", "All"),
    ("1", DUC, DUC, "Sign in as Emma Wilson (tourist). Open the hub list, then open the Binh Thanh hub", "Binh Thanh is Busy (8 of 8): the order is refused and District 1 is suggested", "UC03"),
    ("2", DUC, DUC, "At District 1 order 2 × special combination pho + 1 peach tea to the Rex Hotel, voucher SAVE20K, pay by card, then confirm", "Price: food 190,000 + fee 15,000 − voucher 20,000 = 185,000; receipt shows Placed and Authorised", "UC03"),
    ("3", DUC, DUC, "Switch to Le Thi Hoa (kitchen, hub 1): confirm, start preparing and mark the order ready; mark an item sold out", "The order moves through the states; the sold-out item disappears for customers", "UC07-09"),
    ("4", MINH, MINH, "Switch to Huynh Van Minh (shipper, hub 1): take the order, pick it up, try a cash amount that is too low, then the exact amount", "Wrong cash is refused; the exact cash is recorded; the shift cash total goes up", "UC10"),
    ("5", DUC, DUC, "Switch to Phan Thi Uyen (admin): create a voucher, activate it, deactivate an old one, try to delete an active one", "Draft, then Active; deactivated voucher refused; delete of an active voucher refused", "UC15"),
    ("6", MINH, MINH, "Switch to Vu Duc Vinh (manager): open the reports for the last 14 days, then filter on Binh Thanh", "Sales, workload and delivery tables; Binh Thanh has the longest delivery times", "UC16"),
]


def build():
    wb = Workbook()
    thin = Side(style="thin", color="CBD5E1")
    border = Border(left=thin, right=thin, top=thin, bottom=thin)
    head_fill = PatternFill("solid", fgColor=NAVY)
    head_font = Font(name="Calibri", bold=True, color="FFFFFF", size=11)
    body = Font(name="Calibri", size=11, color=INK)
    wrap = Alignment(wrap_text=True, vertical="top")

    # ------------------------------------------------------------------ Lists
    ls = wb.active
    ls.title = "Lists"
    for c, (h, vals) in enumerate([("Owner", [DUC, MINH, BOTH]), ("Status", STATUS), ("Priority", PRIORITY), ("Yes / No", ["Yes", "No"])], 1):
        ls.cell(1, c, h).font = Font(bold=True)
        for r, v in enumerate(vals, 2):
            ls.cell(r, c, v)
        ls.column_dimensions[get_column_letter(c)].width = 20

    # ------------------------------------------------------------------ Tasks
    ws = wb.create_sheet("Tasks", 0)
    ws["A1"] = "Demo task tracker · Team F6 · SaigonBite"
    ws["A1"].font = Font(name="Calibri", bold=True, size=18, color=NAVY)
    ws["A2"] = ("One row per job. Pick the Owner, Status and Priority from the drop-down lists. Add new jobs in the empty rows under the list "
                "(the Summary sheet counts rows 5 to 300). Evidence = a link, a commit or a file name that proves the job is done.")
    ws["A2"].font = Font(name="Calibri", italic=True, size=10, color=GREY)
    ws.merge_cells("A2:K2")
    ws["A2"].alignment = Alignment(wrap_text=True, vertical="top")
    ws.row_dimensions[2].height = 32
    headers = ["ID", "Area", "Task", "Use case", "Owner", "Priority", "Due date", "Status", "Done on", "Evidence (link, commit, file)", "Notes"]
    for c, h in enumerate(headers, 1):
        cell = ws.cell(4, c, h)
        cell.fill, cell.font, cell.border = head_fill, head_font, border
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    ws.row_dimensions[4].height = 30
    for i, (area, task, uc, owner, prio, status, note) in enumerate(TASKS):
        r = 5 + i
        vals = [f"T-{i + 1:02d}", area, task, uc, owner, prio, None, status, None, None, note]
        for c, v in enumerate(vals, 1):
            cell = ws.cell(r, c, v)
            cell.font, cell.border, cell.alignment = body, border, wrap
        ws.cell(r, 7).number_format = "dd/mm/yyyy"
        ws.cell(r, 9).number_format = "dd/mm/yyyy"
    last_data = 4 + len(TASKS)
    for r in range(last_data + 1, 41):            # empty rows with the same look, ready for new jobs
        for c in range(1, 12):
            cell = ws.cell(r, c)
            cell.font, cell.border, cell.alignment = body, border, wrap
        ws.cell(r, 7).number_format = "dd/mm/yyyy"
        ws.cell(r, 9).number_format = "dd/mm/yyyy"
    for col, w in zip("ABCDEFGHIJK", [7, 19, 62, 12, 16, 10, 12, 13, 12, 32, 38]):
        ws.column_dimensions[col].width = w
    ws.freeze_panes = "D5"
    ws.auto_filter.ref = f"A4:K{LAST}"

    dv_owner = DataValidation(type="list", formula1="=Lists!$A$2:$A$4", allow_blank=True)
    dv_status = DataValidation(type="list", formula1="=Lists!$B$2:$B$5", allow_blank=True)
    dv_prio = DataValidation(type="list", formula1="=Lists!$C$2:$C$4", allow_blank=True)
    dv_date = DataValidation(type="date", operator="greaterThan", formula1="43831", allow_blank=True, showErrorMessage=True,
                             errorTitle="Date", error="Enter a date, for example 25/11/2026.")
    for dv, col in ((dv_owner, "E"), (dv_prio, "F"), (dv_status, "H"), (dv_date, "G"), (dv_date, "I")):
        ws.add_data_validation(dv)
        dv.add(f"{col}5:{col}{LAST}")

    rng = f"A5:K{LAST}"
    ws.conditional_formatting.add("H5:H%d" % LAST, FormulaRule(formula=['$H5="Done"'], fill=PatternFill("solid", bgColor="D1E7DD", fgColor="D1E7DD"), font=Font(color="0F5132", bold=True)))
    ws.conditional_formatting.add("H5:H%d" % LAST, FormulaRule(formula=['$H5="In progress"'], fill=PatternFill("solid", bgColor="FFF3CD", fgColor="FFF3CD"), font=Font(color="664D03", bold=True)))
    ws.conditional_formatting.add("H5:H%d" % LAST, FormulaRule(formula=['$H5="Blocked"'], fill=PatternFill("solid", bgColor="F8D7DA", fgColor="F8D7DA"), font=Font(color="842029", bold=True)))
    ws.conditional_formatting.add("H5:H%d" % LAST, FormulaRule(formula=['$H5="To do"'], fill=PatternFill("solid", bgColor="E9EEF5", fgColor="E9EEF5"), font=Font(color=INK)))
    ws.conditional_formatting.add("E5:E%d" % LAST, FormulaRule(formula=['LEFT($E5,3)="Duc"'], fill=PatternFill("solid", bgColor="FDEBDD", fgColor="FDEBDD"), font=Font(color="9A3412", bold=True)))
    ws.conditional_formatting.add("E5:E%d" % LAST, FormulaRule(formula=['LEFT($E5,4)="Minh"'], fill=PatternFill("solid", bgColor="DCE8F7", fgColor="DCE8F7"), font=Font(color=NAVY, bold=True)))
    ws.conditional_formatting.add("E5:E%d" % LAST, FormulaRule(formula=['$E5="Both"'], fill=PatternFill("solid", bgColor="EDE9FE", fgColor="EDE9FE"), font=Font(color="5B21B6", bold=True)))
    ws.conditional_formatting.add("F5:F%d" % LAST, FormulaRule(formula=['$F5="High"'], font=Font(color="B91C1C", bold=True)))
    ws.conditional_formatting.add("G5:G%d" % LAST, FormulaRule(formula=['AND($G5<>"",$G5<TODAY(),$H5<>"Done")'], fill=PatternFill("solid", bgColor="F8D7DA", fgColor="F8D7DA"), font=Font(color="842029", bold=True)))
    ws.conditional_formatting.add(rng, FormulaRule(formula=['$H5="Done"'], font=Font(color="6B7280")))
    ws.sheet_view.zoomScale = 100

    # ------------------------------------------------------------------ Summary
    sm = wb.create_sheet("Summary", 1)
    sm["A1"] = "Summary · who has how much left"
    sm["A1"].font = Font(name="Calibri", bold=True, size=18, color=NAVY)
    sm["A3"], sm["A4"] = "Hand-in deadline (type the date)", "Days left"
    sm["B3"].fill = PatternFill("solid", fgColor="FFF3CD")
    sm["B3"].number_format = "dd/mm/yyyy"
    sm["B3"].border = border
    sm["B4"] = '=IF(B3="","set the deadline in B3",B3-TODAY())'
    for c in ("A3", "A4"):
        sm[c].font = Font(bold=True, color=NAVY)
    sm["D3"], sm["D4"] = "Overdue jobs", "Blocked jobs"
    sm["E3"] = f'=COUNTIFS(Tasks!$G$5:$G${LAST},"<"&TODAY(),Tasks!$G$5:$G${LAST},"<>",Tasks!$H$5:$H${LAST},"<>Done")'
    sm["E4"] = f'=COUNTIFS(Tasks!$H$5:$H${LAST},"Blocked")'
    for c in ("D3", "D4"):
        sm[c].font = Font(bold=True, color=NAVY)
    for c in ("E3", "E4"):
        sm[c].font = Font(bold=True, size=14, color="B91C1C")

    sm["A6"] = "By person"
    sm["A6"].font = Font(bold=True, size=14, color=NAVY)
    cols = ["Owner"] + STATUS + ["Total", "% done"]
    for c, h in enumerate(cols, 1):
        cell = sm.cell(7, c, h)
        cell.fill, cell.font, cell.border = head_fill, head_font, border
        cell.alignment = Alignment(horizontal="center" if c > 1 else "left")
    for r, owner in enumerate([DUC, MINH, BOTH], 8):
        sm.cell(r, 1, owner)
        for c, st in enumerate(STATUS, 2):
            sm.cell(r, c, f'=COUNTIFS(Tasks!$E$5:$E${LAST},$A{r},Tasks!$H$5:$H${LAST},{get_column_letter(c)}$7)')
        sm.cell(r, 6, f"=SUM(B{r}:E{r})")
        sm.cell(r, 7, f'=IF(F{r}=0,"",E{r}/F{r})')
    sm.cell(11, 1, "Team total")
    for c in range(2, 7):
        L = get_column_letter(c)
        sm.cell(11, c, f"=SUM({L}8:{L}10)")
    sm.cell(11, 7, '=IF(F11=0,"",E11/F11)')
    for r in range(8, 12):
        for c in range(1, 8):
            cell = sm.cell(r, c)
            cell.border, cell.font = border, Font(bold=(r == 11), color=INK)
            if c > 1:
                cell.alignment = Alignment(horizontal="center")
        sm.cell(r, 7).number_format = "0%"
    sm["A12"] = "Jobs marked Both count once, in the Both row. Open jobs of a person = To do + In progress + Blocked."
    sm["A12"].font = Font(italic=True, size=10, color=GREY)

    sm["A14"] = "By area"
    sm["A14"].font = Font(bold=True, size=14, color=NAVY)
    for c, h in enumerate(["Area", "Jobs", "Done", "Open", "% done"], 1):
        cell = sm.cell(15, c, h)
        cell.fill, cell.font, cell.border = head_fill, head_font, border
        cell.alignment = Alignment(horizontal="center" if c > 1 else "left")
    areas = list(dict.fromkeys(t[0] for t in TASKS))
    for r, a in enumerate(areas, 16):
        sm.cell(r, 1, a)
        sm.cell(r, 2, f'=COUNTIFS(Tasks!$B$5:$B${LAST},$A{r})')
        sm.cell(r, 3, f'=COUNTIFS(Tasks!$B$5:$B${LAST},$A{r},Tasks!$H$5:$H${LAST},"Done")')
        sm.cell(r, 4, f"=B{r}-C{r}")
        sm.cell(r, 5, f'=IF(B{r}=0,"",C{r}/B{r})')
        for c in range(1, 6):
            cell = sm.cell(r, c)
            cell.border, cell.font = border, Font(color=INK)
            if c > 1:
                cell.alignment = Alignment(horizontal="center")
        sm.cell(r, 5).number_format = "0%"
    sm.column_dimensions["A"].width = 34
    for col in "BCDEFG":
        sm.column_dimensions[col].width = 13
    sm.column_dimensions["D"].width = 15

    ch = BarChart()
    ch.type, ch.grouping, ch.overlap = "bar", "stacked", 100
    ch.title = "Jobs per person, by status"
    ch.y_axis.title, ch.height, ch.width = "Number of jobs", 7.5, 16
    ch.add_data(Reference(sm, min_col=2, max_col=5, min_row=7, max_row=10), titles_from_data=True)
    ch.set_categories(Reference(sm, min_col=1, min_row=8, max_row=10))
    for s, color in zip(ch.series, ["9AA6B8", "F2B705", "B91C1C", "15803D"]):
        s.graphicalProperties.solidFill = color
        s.graphicalProperties.line.solidFill = color
    ch.legend.position = "b"
    sm.add_chart(ch, "I3")

    # ------------------------------------------------------------------ Demo run-through
    dr = wb.create_sheet("Demo run-through", 2)
    dr["A1"] = "Demo run-through · who drives each step (about 5 minutes)"
    dr["A1"].font = Font(name="Calibri", bold=True, size=18, color=NAVY)
    dr["A2"] = "Driver = who clicks. Explains = who talks. Tick Rehearsed when you did the step together without a mistake."
    dr["A2"].font = Font(italic=True, size=10, color=GREY)
    dh = ["Step", "Driver", "Explains", "What to do", "What the audience should see", "Use case", "Rehearsed?", "Problems found"]
    for c, h in enumerate(dh, 1):
        cell = dr.cell(4, c, h)
        cell.fill, cell.font, cell.border = head_fill, head_font, border
        cell.alignment = Alignment(vertical="center", wrap_text=True)
    for i, (step, driver, expl, what, see, uc) in enumerate(STEPS):
        r = 5 + i
        for c, v in enumerate([step, driver, expl, what, see, uc, "No", None], 1):
            cell = dr.cell(r, c, v)
            cell.font, cell.border, cell.alignment = body, border, wrap
    for col, w in zip("ABCDEFGH", [6, 16, 16, 62, 52, 10, 12, 34]):
        dr.column_dimensions[col].width = w
    dr.freeze_panes = "A5"
    dv2 = DataValidation(type="list", formula1="=Lists!$A$2:$A$3", allow_blank=True)
    dv3 = DataValidation(type="list", formula1="=Lists!$D$2:$D$3", allow_blank=True)
    dr.add_data_validation(dv2)
    dr.add_data_validation(dv3)
    dv2.add("B5:C30")
    dv3.add("G5:G30")
    dr.conditional_formatting.add("G5:G30", FormulaRule(formula=['$G5="Yes"'], fill=PatternFill("solid", bgColor="D1E7DD", fgColor="D1E7DD"), font=Font(color="0F5132", bold=True)))
    dr.conditional_formatting.add("G5:G30", FormulaRule(formula=['$G5="No"'], fill=PatternFill("solid", bgColor="FFF3CD", fgColor="FFF3CD"), font=Font(color="664D03")))
    dr.conditional_formatting.add("B5:C30", FormulaRule(formula=['LEFT(B5,3)="Duc"'], fill=PatternFill("solid", bgColor="FDEBDD", fgColor="FDEBDD"), font=Font(color="9A3412", bold=True)))
    dr.conditional_formatting.add("B5:C30", FormulaRule(formula=['LEFT(B5,4)="Minh"'], fill=PatternFill("solid", bgColor="DCE8F7", fgColor="DCE8F7"), font=Font(color=NAVY, bold=True)))
    last_dr = 4 + len(STEPS)
    dr.cell(last_dr + 2, 1, "Rehearsed steps").font = Font(bold=True, color=NAVY)
    dr.cell(last_dr + 2, 4, f'=COUNTIF(G5:G{last_dr},"Yes")&" of "&COUNTA(A5:A{last_dr})&" steps rehearsed"').font = Font(bold=True, color=INK)

    wb.move_sheet("Lists", offset=10)
    ls.sheet_properties.tabColor = "9AA6B8"
    ws.sheet_properties.tabColor = ORANGE
    sm.sheet_properties.tabColor = BLUE
    dr.sheet_properties.tabColor = NAVY
    for sh in (ws, sm, dr):
        sh.sheet_view.showGridLines = False
    for sh in (ws, sm, dr):
        sh.page_setup.orientation = "landscape"
        sh.page_setup.fitToWidth = 1
        sh.page_setup.fitToHeight = 0
        sh.sheet_properties.pageSetUpPr.fitToPage = True
    wb.save(OUT)
    print(f"wrote {OUT} ({len(TASKS)} jobs, {len(STEPS)} demo steps)")


if __name__ == "__main__":
    build()
