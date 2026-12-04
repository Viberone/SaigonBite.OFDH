HTML mock-ups for the Figma design (Part 2, section 4.3.3)
===========================================================

Files (open any of them in a browser to see the frames)
  uc03.html   UC03 Place an Order        5 screens   author 523C0007
  uc15.html   UC15 Manage Vouchers       6 screens   author 523C0007
  uc10.html   UC10 Deliver an Order      3 screens   author 523C0001
  uc16.html   UC16 Management Reports    1 screen    author 523C0001

Every screen is one element with its own id (for example "uc03-3-order-form"), exactly 1280 px wide,
and is labelled above with the SSD message it answers. The files are plain HTML and inline CSS:
no scripts, no web fonts, no libraries. Numbers are sample data from the demo database.

Getting them into Figma
  Figma cannot open HTML by itself. Use an HTML-to-Figma import plugin from the Figma Community
  (for example "html.to.design"), and import each file (or each frame). Check the plugin's own
  instructions: some take an uploaded HTML file, some take a web address.
  If a plugin only takes a web address, run a local web server in this folder first, for example:
      python -m http.server 8000      then use http://localhost:8000/uc03.html
  After importing:
    1. Keep one Figma page per use case (UC03, UC15, UC10, UC16).
    2. Name each frame like its id and keep the label above it: it shows the SSD message.
    3. Turn the colours and text styles into Figma styles (navy 0B3D73, blue 1D5FA8, orange E8590C).
    4. Optional prototype links: hub card -> order form -> price -> receipt (UC03),
       shipper board -> confirm delivery (UC10).

If the import is messy, the fallback is to place the screenshots in ../ui/ (taken from the running
application) into Figma and draw over them.

Regenerate:  python tools/build_figma_html.py     (from the Part2 folder)
AI-assisted draft (Claude), reviewed by the team.
