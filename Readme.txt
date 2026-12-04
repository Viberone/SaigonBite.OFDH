SaigonBite Online Food Delivery Hub (OFDH) - Team F6
RAD (Requirements Analysis and Design), Sem01_2627 - Lecturer: Mr. Trung Pham
=====================================================================================

1. WHAT THIS IS
---------------
Part 2 (BRS and SRS report + working system) of the RAD final project. SaigonBite is a food delivery
platform with a hub model: customers order from a hub, the hub kitchen prepares the order, a shipper
delivers it, and managers read the reports. This repository holds the report, the models, the UI
material and a working web application for the four main use cases of our team.

Team F6
  523C0007  Nguyen Minh Duc     UC03 Place an Order        UC15 Manage Vouchers
  523C0001  Nguyen Hoang Minh   UC10 Deliver an Order      UC16 Produce Management Reports

Links
  GitHub repository : https://github.com/Viberone/SaigonBite.OFDH      (release tag v1.0-part2: to be created by the team)
  Figma prototype   : https://www.figma.com/design/omwXkYCDtU3yOn3mJifQCd/RAD_FINAL?node-id=0-1&t=Ho4jgDBLZETiU4JI-1
  Part 3 video      : not recorded yet (Part 3 is presented separately)

2. THE FOUR USE CASES IN THE SYSTEM
-----------------------------------
  UC03 Place an Order (Duc)      Choose a hub (busy hubs are refused and quieter hubs are suggested),
                                 enter items / address / voucher / payment, see the full price, get a
                                 receipt. Order state machine: Placed, Confirmed, Preparing,
                                 ReadyForPickup, OutForDelivery, Delivered (or Cancelled, Rejected,
                                 DeliveryFailed).
  UC15 Manage Vouchers (Duc)     Admin creates, edits, activates and ends vouchers. Voucher state
                                 machine: Draft, Active, Deactivated; Expired is derived from the dates. Field validation with
                                 clear error messages.
  UC10 Deliver an Order (Minh)   Shipper board, pick up, drive, confirm delivery; for cash on delivery
                                 the amount collected must match the order total. Delivery state machine:
                                 Assigned, PickedUp, Delivered (or Failed).
  UC16 Management Reports (Minh) Manager chooses a period and gets sales, orders, delivery and voucher
                                 figures computed from the stored data.

3. TECHNOLOGY AND DESIGN
------------------------
  ASP.NET Core MVC on .NET 10, C#, SQLite (Microsoft.Data.Sqlite, hand-written SQL), xUnit.
  Layers (one namespace per layer, as in the design class diagrams):
      Controllers/    view-controller layer (one controller per use case)
      Views/          Razor pages
      Domain/         business objects, state machines, pricing and business rules
      DataAccess/     one DAO per aggregate (Order, Voucher, Delivery, Report, People, Catalogue)
      Integration/    external services behind interfaces; mock adapters for the map and the payment gateway
      Infrastructure/ current-user selection and formatting helpers
  The database tables and the demo data are in src/SaigonBite.Web/Database/schema.sql and seed.sql.

4. FOLDER GUIDE
---------------
  Readme.txt                                  this file
  TeamF6_BRS_SRS_for_SaigonBite.pdf / .docx   Part 2 report (BRS and SRS)
  TeamF6_Demo_Task_Tracker.xlsx               who does which demo task, with status
  SaigonBite.slnx                             solution file
  src/SaigonBite.Web/                         the application
  tests/SaigonBite.Tests/                     39 xUnit tests derived from the use case post-conditions
                                              (UC03, UC15, UC10, UC16 and integration tests)
  models/*.mmd                                modelling sources (Mermaid): activity, SSD, state, domain,
                                              design class, sequence and database diagrams
  models/out/                                 the rendered diagrams (PNG and SVG) used in the report
  docs/ui/                                    screenshots of the running application
  docs/ui-progression/                        every screen at four levels: sketch, wireframe, mock-up, prototype
  docs/figma/                                 HTML mock-ups that were imported into Figma
  docs/test-results/results.trx               the test run of the submitted version
  report/                                     scripts that build the report from the course template
  tools/                                      seed generator, diagram renderer, screenshot and UI tools

5. RUN IT
---------
  1. Install the .NET SDK 10.
  2. Run the tests (expect 39 passed):
         dotnet test
  3. Start the application:
         dotnet run --project src/SaigonBite.Web --urls http://localhost:5080
  4. Open http://localhost:5080 and pick a demo user on the first page:
         customer (UC03), admin (UC15), shipper (UC10), manager (UC16), kitchen (hub kitchen board).
     To start again from the demo data add:  --Database:Reset=true
  The SQLite file is created in App_Data/ on first start and is not committed.

6. REBUILD THE ARTEFACTS (OPTIONAL)
-----------------------------------
  python tools/generate_seed.py            regenerate Database/seed.sql
  cd tools && npm install && cd ..         one-time setup of the Node tools
  node tools/render_diagrams.js            render models/*.mmd to models/out (needs Microsoft Edge)
  node tools/capture_ui.js                 screenshots of the running application (port 5081)
  node tools/render_ui_progression.js      sketch / wireframe / mock-up versions of the screens
  python tools/build_figma_html.py         HTML mock-ups for Figma
  python tools/build_task_tracker.py       demo task tracker workbook
  python report/build_report.py            rebuild the report (needs Word or WPS)

7. HOW WE USED GIT
------------------
  main line : master (default branch); features are developed on short branches and merged with a
              merge commit so that the branch history stays visible.
  Branches of the final delivery (all merged into master):
      chore/readme-and-tracking  Readme rewrite, test results, demo task tracker
      feature/ui-progression     sketch, wireframe, mock-up and prototype screens of the four use cases
      feature/figma-mockups      HTML mock-ups for Figma, with their build script
      docs/part2-report          report content, scripts and the rebuilt report files
  Each member's own contribution is judged from the author of the commits in the history together
  with the Contribution Statement in the report. Commits were made under the account that pushed them.

8. KNOWN LIMITS (HONEST LIST)
-----------------------------
  - The map service and the payment gateway are mock adapters behind interfaces (no real provider).
  - Single SQLite file, no user passwords: the demo user is chosen from a list (not a real login).
  - Sketches and wireframes in docs/ui-progression were produced from the final screens to show the
    progression; they are not earlier drafts.
  - The Part 3 video is not recorded yet; the Figma link is the team's mock-up file.

9. AI USE
---------
  Drafted with Claude (Anthropic) and reviewed by the team; the usage log is Appendix 5 of the report.
