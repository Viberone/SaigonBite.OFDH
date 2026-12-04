"""Write static HTML mock-ups of the screens of the four main use cases to docs/figma/.

One file per use case (uc03.html, uc15.html, uc10.html, uc16.html) and all.html with everything.
Each screen is a fixed 1280 px wide frame with its own id, labelled with the SSD message it answers.
Plain HTML + inline CSS only (no scripts, no web fonts, no libraries) so it can be imported into Figma.
Usage:  python tools/build_figma_html.py     (from the Part2 folder)
AI-assisted draft (Claude); the numbers are sample data of the demo database.
"""
from html import escape
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "docs" / "figma"

CSS = """
* { box-sizing: border-box; }
body { margin: 0; padding: 48px 0 80px; background: #E9EEF5; font-family: "Segoe UI", Arial, sans-serif; color: #1F2937; font-size: 15px; line-height: 1.4; }
.page-title { width: 1280px; margin: 0 auto 36px; }
.page-title h1 { margin: 0 0 6px; font-size: 30px; color: #0B3D73; }
.page-title p { margin: 0; color: #5B6472; }
.slot { width: 1280px; margin: 0 auto 64px; }
.label { display: flex; align-items: center; margin-bottom: 12px; }
.label .tag { background: #E8590C; color: #FFFFFF; font-weight: 700; font-size: 13px; padding: 5px 12px; border-radius: 14px; margin-right: 12px; }
.label .tag.blue { background: #1D5FA8; }
.label .txt { font-size: 15px; color: #0B3D73; font-weight: 700; }
.label .ssd { font-size: 14px; color: #5B6472; margin-left: 12px; font-family: Consolas, "Courier New", monospace; }
.screen { width: 1280px; background: #F5F8FC; border: 1px solid #CBD5E1; border-radius: 10px; overflow: hidden; }
.nav { height: 56px; background: #0B3D73; display: flex; align-items: center; padding: 0 32px; color: #FFFFFF; }
.nav .brand { font-size: 20px; font-weight: 700; margin-right: 32px; }
.nav .brand span { font-weight: 300; }
.nav .link { color: #D5E3F5; margin-right: 24px; font-size: 15px; }
.nav .spacer { flex: 1; }
.nav .who { font-size: 13px; color: #D5E3F5; margin-right: 16px; }
.nav .btn-out { border: 1px solid #FFFFFF; border-radius: 6px; padding: 5px 12px; font-size: 13px; }
.main { padding: 32px 48px 48px; }
h1.t { font-size: 32px; margin: 0 0 6px; color: #0B3D73; font-weight: 600; }
h2.t { font-size: 20px; margin: 0 0 10px; color: #0B3D73; font-weight: 600; }
.sub { color: #5B6472; margin: 0 0 24px; }
.sub .uc { font-size: 12px; color: #5B6472; margin-left: 6px; }
.grid { display: flex; }
.col { flex: 1; }
.gap { width: 24px; flex: none; }
.card { background: #FFFFFF; border-radius: 10px; padding: 20px; box-shadow: 0 1px 3px rgba(11,61,115,0.18); }
.btn { display: inline-block; border-radius: 6px; padding: 9px 18px; font-weight: 600; font-size: 15px; text-align: center; }
.btn.accent { background: #E8590C; color: #FFFFFF; }
.btn.primary { background: #1D5FA8; color: #FFFFFF; }
.btn.outline { border: 1px solid #1D5FA8; color: #1D5FA8; }
.btn.danger { border: 1px solid #B91C1C; color: #B91C1C; }
.btn.grey { border: 1px solid #9AA6B8; color: #5B6472; }
.btn.block { display: block; }
.btn.sm { padding: 5px 12px; font-size: 13px; }
.badge { display: inline-block; white-space: nowrap; border-radius: 12px; padding: 2px 10px; font-size: 12px; font-weight: 700; color: #FFFFFF; }
.badge.busy, .badge.red { background: #B91C1C; } .badge.quiet, .badge.green { background: #15803D; } .badge.normal, .badge.grey { background: #6B7280; }
.badge.amber { background: #F2B705; color: #1F2937; } .badge.blue { background: #1D5FA8; }
.alert { border-radius: 8px; padding: 12px 16px; margin-bottom: 20px; }
.alert.err { background: #F8D7DA; color: #842029; } .alert.ok { background: #D1E7DD; color: #0F5132; } .alert.warn { background: #FFF3CD; color: #664D03; }
.alert ul { margin: 0; padding-left: 20px; }
table.t { width: 100%; border-collapse: collapse; background: #FFFFFF; }
table.t th { text-align: left; padding: 10px 12px; border-bottom: 2px solid #CBD5E1; color: #0B3D73; font-size: 14px; }
table.t td { padding: 10px 12px; border-bottom: 1px solid #E5EAF2; vertical-align: middle; }
table.t .r { text-align: right; }
table.t .muted { color: #5B6472; font-size: 13px; }
.field { margin-bottom: 14px; }
.field label { display: block; font-weight: 700; margin-bottom: 5px; font-size: 14px; }
.input { min-height: 40px; background: #FFFFFF; border: 1px solid #B7C3D3; border-radius: 6px; padding: 9px 12px; color: #1F2937; }
.input.ro { background: #E9EEF5; color: #5B6472; }
.input.qty { width: 64px; text-align: center; padding: 5px 8px; }
.radio { display: flex; align-items: center; margin: 4px 0; }
.dot { width: 16px; height: 16px; border-radius: 8px; border: 2px solid #9AA6B8; margin-right: 10px; flex: none; }
.dot.on { border: 5px solid #1D5FA8; background: #FFFFFF; }
.steps { display: flex; margin-bottom: 24px; }
.steps .s { border: 1px solid #CBD5E1; background: #FFFFFF; color: #5B6472; border-radius: 12px; padding: 3px 12px; font-size: 13px; margin-right: 8px; }
.steps .s.on { background: #1D5FA8; border-color: #1D5FA8; color: #FFFFFF; font-weight: 700; }
.price .row { display: flex; justify-content: space-between; padding: 9px 0; border-bottom: 1px solid #E5EAF2; }
.price .row.green { color: #15803D; } .price .row.red { color: #B91C1C; }
.price .total { display: flex; justify-content: space-between; padding: 12px 0 0; border-top: 2px solid #0B3D73; font-size: 20px; font-weight: 700; margin-top: 4px; }
.hubcard { flex: 1; }
.hubcard h3 { margin: 0 0 4px; font-size: 18px; color: #0B3D73; }
.small { font-size: 13px; color: #5B6472; }
.kpi { flex: 1; }
.kpi .v { font-size: 26px; font-weight: 700; color: #0B3D73; }
.kpi .k { font-size: 13px; color: #5B6472; }
.filters { display: flex; align-items: flex-end; }
.filters .field { margin: 0 20px 0 0; }
.note { margin-top: 10px; font-size: 13px; color: #5B6472; font-style: italic; }
.chips { display: flex; margin-bottom: 16px; }
.chip { border: 1px solid #1D5FA8; color: #1D5FA8; border-radius: 6px; padding: 4px 12px; font-size: 13px; margin-right: 8px; }
.chip.on { background: #1D5FA8; color: #FFFFFF; }
.foot { border-top: 1px solid #CBD5E1; padding: 14px 48px; font-size: 13px; color: #5B6472; }
.dl { display: flex; margin: 6px 0; } .dl .k { width: 150px; font-weight: 700; flex: none; } .dl .v { flex: 1; }
"""

CUSTOMER_NAV = [("Order food", True), ("My orders", False)]


def nav(user, role, links):
    l = "".join(f'<span class="link">{escape(t)}</span>' for t in links)
    return (f'<div class="nav"><span class="brand">SaigonBite <span>OFDH</span></span>{l}<span class="spacer"></span>'
            f'<span class="who">{escape(user)} · {escape(role)}</span><span class="btn-out">Switch user</span></div>')


def screen(sid, uc, num, title, ssd, owner, user, role, links, body, tag_blue=False):
    tag = f"{uc} · screen {num}"
    return (f'<div class="slot" id="{sid}-slot"><div class="label"><span class="tag{" blue" if tag_blue else ""}">{escape(tag)}</span>'
            f'<span class="txt">{escape(title)}</span><span class="ssd">answers: {escape(ssd)}</span></div>'
            f'<div class="screen" id="{sid}">{nav(user, role, links)}<div class="main">{body}</div>'
            f'<div class="foot">SaigonBite Online Food Delivery Hub · Team F6 · RAD Sem01_2627 · mock-up, owner {escape(owner)}</div></div></div>')


def page(title, intro, screens):
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=1280">'
            f'<title>{escape(title)}</title><style>{CSS}</style></head><body>'
            f'<div class="page-title"><h1>{escape(title)}</h1><p>{escape(intro)}</p></div>{"".join(screens)}</body></html>')


def vnd(n):
    return f"{n:,} ₫"


# ----------------------------------------------------------------------------- UC03 Place an Order (523C0007)
def uc03():
    cust = ("Emma Wilson", "Customer", ["Order food", "My orders"])
    S = []
    hubs = [("SaigonBite Hub District 1", "12 Ton That Dam, Quan 1", "Normal", 3, 10, "1.5 km from your Rex Hotel", False),
            ("SaigonBite Hub Binh Thanh", "88 Xo Viet Nghe Tinh, Binh Thanh", "Busy", 8, 8, "4.0 km from your Rex Hotel", False),
            ("SaigonBite Hub District 7", "25 Nguyen Thi Thap, Quan 7", "Quiet", 0, 6, "6.9 km from your Rex Hotel", False)]
    cards = ""
    for i, (n, a, lab, act, cap, dist, _) in enumerate(hubs):
        btn = "outline grey" if lab == "Busy" else "accent"
        cards += (f'<div class="card hubcard"><div style="display:flex;justify-content:space-between"><h3>{n}</h3>'
                  f'<span class="badge {lab.lower()}">{lab}</span></div><div class="small">{a}</div>'
                  f'<p class="small" style="margin:10px 0 2px">Kitchen load: {act} of {cap} orders ({act * 100 // cap}%)</p>'
                  f'<p class="small" style="margin:0 0 14px">{dist}</p><span class="btn {btn} block">See menu and order</span></div>'
                  + ('<div class="gap"></div>' if i < 2 else ""))
    S.append(screen("uc03-1-choose-hub", "UC03", 1, "Choose a hub", "selectHub(hubId)", "523C0007", *cust,
                    '<h1 class="t">Choose a hub</h1><p class="sub">Each hub cooks for all our brands. A <b>quiet</b> hub gives 10% off food (up to 20,000 ₫); a <b>busy</b> hub cannot take new orders right now.</p>'
                    f'<div class="grid">{cards}</div>'))
    S.append(screen("uc03-2-hub-busy", "UC03", 2, "Hub is busy: quieter hubs suggested", "selectHub(hubId) [load ≥ 100%]", "523C0007", *cust,
                    '<h1 class="t">SaigonBite Hub Binh Thanh is busy</h1>'
                    '<div class="alert warn">The kitchen is at full capacity (8 of 8 orders), so it cannot take new orders right now. Try a quieter hub nearby:</div>'
                    '<div class="card" style="padding:0">'
                    '<div style="display:flex;justify-content:space-between;padding:16px 20px;border-bottom:1px solid #E5EAF2"><span><b>SaigonBite Hub District 7</b> · Quan 7 · 6.9 km from your Rex Hotel</span><span class="badge quiet">Quiet</span></div>'
                    '<div style="display:flex;justify-content:space-between;padding:16px 20px"><span><b>SaigonBite Hub District 1</b> · Quan 1 · 1.5 km from your Rex Hotel</span><span class="badge normal">Normal</span></div></div>'))
    menu = [("Banh Mi Bros", [("Iced milk coffee", "Ca phe sua da", 25000, 0, True), ("Pork banh mi", "Banh mi thit", 35000, 0, True)]),
            ("Green Bowl", [("Peach tea", "Tra dao", 30000, 1, True), ("Shrimp salad", "Salad tom", 75000, 0, False)]),
            ("Pho Saigon", [("Rare beef pho", "Pho bo tai", 65000, 0, True), ("Special combination pho", "Pho dac biet", 80000, 2, True)])]
    left = ""
    for brand, items in menu:
        rows = ""
        for en, vi, price, q, ok in items:
            ctl = f'<span class="input qty">{q}</span>' if ok else '<span class="badge grey">Sold out</span>'
            rows += (f'<tr><td><b>{en}</b><br><span class="muted">{vi}</span></td><td class="r">{vnd(price)}</td><td class="r" style="width:110px">{ctl}</td></tr>')
        left += f'<div class="card" style="margin-bottom:16px"><h2 class="t">{brand}</h2><table class="t">{rows}</table></div>'
    right = ('<div class="card"><div class="field"><label>Deliver to</label><div class="input">Rex Hotel: 141 Nguyen Hue, Quan 1 (hotel)</div></div>'
             '<div class="field"><label>Voucher (optional, one per order)</label><div class="input">SAVE20K</div></div>'
             '<div class="field"><label>Payment</label><div class="radio"><span class="dot"></span>Cash on delivery</div>'
             '<div class="radio"><span class="dot on"></span>International card (Visa, Mastercard)</div></div>'
             '<span class="btn accent block">Show full price</span></div>')
    S.append(screen("uc03-3-order-form", "UC03", 3, "Order form", "enterOrderDetails(items, addressId, voucherCode, paymentMethod)", "523C0007", *cust,
                    '<h1 class="t">SaigonBite Hub District 1</h1><p class="sub">Step 1 of 3 · choose items, address, voucher and payment.<span class="uc">UC03 Place an Order · 523C0007</span></p>'
                    f'<div class="grid"><div class="col" style="flex:1.45">{left}</div><div class="gap"></div><div class="col">{right}</div></div>'))
    price = ('<div class="price"><div class="row"><span>Food subtotal</span><span>190,000 ₫</span></div>'
             '<div class="row"><span>Delivery fee (1.5 km, billed 2 km)</span><span>15,000 ₫</span></div>'
             '<div class="row green"><span>Voucher SAVE20K</span><span>−20,000 ₫</span></div>'
             '<div class="total"><span>Total</span><span>185,000 ₫</span></div></div>')
    S.append(screen("uc03-4-price", "UC03", 4, "Confirm your order: the full price", "full price (foodSubtotal, deliveryFee, discounts, total)", "523C0007", *cust,
                    '<h1 class="t">Confirm your order</h1><p class="sub">Step 2 of 3 · check the full price, then confirm.<span class="uc">UC03 Place an Order · 523C0007</span></p>'
                    '<div class="grid"><div class="col"><div class="card"><h2 class="t">SaigonBite Hub District 1</h2>'
                    '<table class="t"><tr><td>1 × Peach tea</td><td class="r">30,000 ₫</td></tr><tr><td>2 × Special combination pho</td><td class="r">160,000 ₫</td></tr></table>'
                    '<p style="margin:14px 0 4px"><b>Deliver to:</b> Rex Hotel: 141 Nguyen Hue, Quan 1</p><p style="margin:0"><b>Payment:</b> International card</p></div></div>'
                    f'<div class="gap"></div><div class="col"><div class="card">{price}<div style="margin-top:18px"><span class="btn accent block">Confirm order · 185,000 ₫</span></div>'
                    '<div style="text-align:center;margin-top:12px;color:#1D5FA8">Change the order</div></div></div></div>'))
    steps = "".join(f'<span class="s{" on" if i == 0 else ""}">{t}</span>' for i, t in enumerate(["Placed", "Confirmed", "Preparing", "ReadyForPickup", "OutForDelivery", "Delivered"]))
    S.append(screen("uc03-5-receipt", "UC03", 5, "Receipt and tracking", "confirmOrder() → receipt (order Placed)", "523C0007", *cust,
                    '<div class="alert ok">Order #176 is placed. The kitchen has been notified.</div>'
                    '<h1 class="t">Order #176 <span class="badge amber" style="font-size:16px;vertical-align:middle">Placed</span></h1>'
                    '<p class="sub">Receipt and tracking.<span class="uc">UC03 post-condition · UC04 Track an order</span></p>'
                    f'<div class="steps">{steps}</div>'
                    '<div class="grid"><div class="col"><div class="card"><h2 class="t">SaigonBite Hub District 1</h2>'
                    '<table class="t"><tr><td>1 × Peach tea</td><td class="r">30,000 ₫</td></tr><tr><td>2 × Special combination pho</td><td class="r">160,000 ₫</td></tr></table>'
                    '<p style="margin:14px 0 4px"><b>Deliver to:</b> 141 Nguyen Hue, Quan 1</p><p style="margin:0 0 4px"><b>Placed:</b> 12/11/2026 12:10</p>'
                    '<p style="margin:0 0 14px"><b>Payment:</b> Card · Authorised (MOCK-50001)</p><span class="btn danger sm">Cancel order (only before the kitchen confirms)</span></div></div>'
                    f'<div class="gap"></div><div class="col"><div class="card">{price}</div></div></div>'))
    return page("UC03 Place an Order · screens (author 523C0007)",
                "Customer flow, from the SSD: selectHub → enterOrderDetails → confirmOrder. Each frame is 1280 px wide.", S)


# ----------------------------------------------------------------------------- UC15 Manage Vouchers (523C0007)
def uc15():
    adm = ("Phan Thi Uyen", "Admin", ["Vouchers"])
    S = []
    rows = [("LUNCH15", "15% off lunch orders, up to 25,000 VND", "15% (max 25,000 VND)", "80,000 ₫", "01/12/2026 – 31/12/2026", "0 / 300", "Draft", "grey"),
            ("SAVE20K", "20,000 VND off orders from 150,000 VND", "20,000 VND", "150,000 ₫", "01/11/2026 – 30/11/2026", "2 / 200", "Active", "green"),
            ("WELCOME10", "10% off the first orders, up to 30,000 VND", "10% (max 30,000 VND)", "100,000 ₫", "01/11/2026 – 31/12/2026", "4 / 500", "Active", "green"),
            ("OCTOBER5", "5% off in October", "5% (max 20,000 VND)", "50,000 ₫", "01/10/2026 – 31/10/2026", "10 / 100", "Expired", "amber"),
            ("RAINYDAY", "15,000 VND off on rainy days", "15,000 VND", "100,000 ₫", "01/10/2026 – 31/12/2026", "0 / 100", "Deactivated", "red")]
    body = "".join(f'<tr><td><b>{c}</b><br><span class="muted">{d}</span></td><td>{disc}</td><td>{mn}</td><td class="muted">{v}</td><td>{u}</td>'
                   f'<td><span class="badge {col}">{st}</span></td><td style="color:#1D5FA8">Open</td></tr>' for c, d, disc, mn, v, u, st, col in rows)
    S.append(screen("uc15-1-voucher-list", "UC15", 1, "Voucher list with status filter", "listVouchers(statusFilter)", "523C0007", *adm,
                    '<div style="display:flex;justify-content:space-between;align-items:center"><h1 class="t">Vouchers</h1><span class="btn accent">New voucher</span></div>'
                    '<p class="sub"><span class="uc" style="margin:0">UC15 Manage Vouchers · 523C0007 · create, view, update, deactivate or delete</span></p>'
                    '<div class="chips"><span class="chip on">All</span><span class="chip">Draft</span><span class="chip">Active</span><span class="chip">Expired</span><span class="chip">Deactivated</span></div>'
                    f'<table class="t"><tr><th>Code</th><th>Discount</th><th>Min. order</th><th>Valid</th><th>Used</th><th>Status</th><th></th></tr>{body}</table>',
                    tag_blue=False))

    def form(sid, num, title, ssd, heading, note, locked, code="", desc="", typ="Percent", val="10", cap="20000", mn="0", start="2026-11-20", end="2026-12-20", lim="100", errors=None):
        ro = " ro" if locked else ""
        err = ""
        if errors:
            err = '<div class="alert err"><ul>' + "".join(f"<li>{e}</li>" for e in errors) + "</ul></div>"
        f = (f'<div class="card" style="width:640px">{err}<div class="grid"><div class="col"><div class="field"><label>Code</label><div class="input{ro}">{code or "e.g. SUMMER10"}</div></div></div><div class="gap"></div>'
             f'<div class="col" style="flex:1.6"><div class="field"><label>Description</label><div class="input">{desc}</div></div></div></div>'
             f'<div class="grid"><div class="col"><div class="field"><label>Type</label><div class="input{ro}">{typ}</div></div></div><div class="gap"></div>'
             f'<div class="col"><div class="field"><label>Value (% or VND)</label><div class="input{ro}">{val}</div></div></div><div class="gap"></div>'
             f'<div class="col"><div class="field"><label>Max discount (VND)</label><div class="input{ro}">{cap}</div></div></div></div>'
             f'<div class="grid"><div class="col"><div class="field"><label>Min. food subtotal</label><div class="input{ro}">{mn}</div></div></div><div class="gap"></div>'
             f'<div class="col"><div class="field"><label>Start date</label><div class="input{ro}">{start}</div></div></div><div class="gap"></div>'
             f'<div class="col"><div class="field"><label>End date</label><div class="input">{end}</div></div></div></div>'
             f'<div class="field" style="width:200px"><label>Usage limit</label><div class="input">{lim}</div></div>'
             f'<span class="btn accent">Save</span><span style="margin-left:16px;color:#1D5FA8">Cancel</span></div>')
        return screen(sid, "UC15", num, title, ssd, "523C0007", *adm,
                      f'<h1 class="t">{heading}</h1><p class="sub">{note}<span class="uc">UC15 Manage Vouchers · 523C0007</span></p>{f}')

    S.append(form("uc15-2-voucher-form", 2, "New voucher form", "createVoucher(code, description, type, value, maxDiscount, minOrderValue, startDate, endDate, usageLimit)",
                  "New voucher", "A new voucher is saved as Draft; activate it when it should go live.", False, "", "", "Percent", "10", "20000", "0"))
    S.append(form("uc15-3-voucher-form-errors", 3, "Form with validation errors", "createVoucher(…) [data invalid]",
                  "New voucher", "A new voucher is saved as Draft; activate it when it should go live.", False, "ab", "", "Percent", "150", "", "0", "2026-11-20", "2026-11-10", "0",
                  ["Code must be 4-15 capital letters or digits.", "Description is required.", "A percentage must be between 1 and 100.",
                   "A percentage voucher needs a maximum discount.", "End date must be on or after the start date.", "Usage limit must be at least 1."]))
    S.append(form("uc15-4-voucher-edit-active", 4, "Edit an Active voucher: terms are locked", "updateVoucher(voucherId, description, endDate, usageLimit)",
                  "Edit voucher SAVE20K", "This voucher is Active: its terms are fixed, so only the description, end date and usage limit can change.", True,
                  "SAVE20K", "20,000 VND off orders from 150,000 VND", "Fixed amount", "20000", "", "150000", "2026-11-01", "2026-11-30", "200"))
    det = ('<div class="card" style="width:640px;margin-bottom:20px"><div class="dl"><span class="k">Description</span><span class="v">15% off lunch orders, up to 25,000 VND</span></div>'
           '<div class="dl"><span class="k">Discount</span><span class="v">15% (max 25,000 VND), on the food subtotal only</span></div>'
           '<div class="dl"><span class="k">Minimum order</span><span class="v">80,000 ₫</span></div>'
           '<div class="dl"><span class="k">Valid</span><span class="v">01/12/2026 to 31/12/2026</span></div>'
           '<div class="dl"><span class="k">Used</span><span class="v">0 of 300 (once per customer)</span></div>'
           '<div class="dl"><span class="k">Created</span><span class="v">20/10/2026 10:00</span></div></div>'
           '<div style="display:flex"><span class="btn primary" style="margin-right:10px">Edit</span><span class="btn accent" style="margin-right:10px">Activate</span>'
           '<span class="btn danger" style="margin-right:10px">Delete draft</span><span class="btn" style="color:#1D5FA8">All vouchers</span></div>')
    S.append(screen("uc15-5-voucher-details-draft", "UC15", 5, "Voucher details: a Draft offers Edit, Activate, Delete", "activateVoucher(id) / deleteVoucher(id)", "523C0007", *adm,
                    '<h1 class="t">Voucher LUNCH15 <span class="badge grey" style="font-size:16px;vertical-align:middle">Draft</span></h1>'
                    f'<p class="sub"><span class="uc" style="margin:0">UC15 Manage Vouchers · 523C0007</span></p>{det}'))
    det2 = det.replace('<span class="btn accent" style="margin-right:10px">Activate</span>', '<span class="btn danger" style="margin-right:10px">Deactivate</span>').replace(
        '<span class="btn danger" style="margin-right:10px">Delete draft</span>', "").replace("LUNCH15", "SAVE20K").replace("Draft", "Active")
    S.append(screen("uc15-6-voucher-details-active", "UC15", 6, "Voucher details: an Active voucher offers Edit, Deactivate", "deactivateVoucher(id)", "523C0007", *adm,
                    '<div class="alert err">SAVE20K has been active, so it is kept for the order history. Deactivate it instead.</div>'
                    '<h1 class="t">Voucher SAVE20K <span class="badge green" style="font-size:16px;vertical-align:middle">Active</span></h1>'
                    f'<p class="sub"><span class="uc" style="margin:0">UC15 Manage Vouchers · 523C0007</span></p>'
                    '<div class="card" style="width:640px;margin-bottom:20px"><div class="dl"><span class="k">Description</span><span class="v">20,000 VND off orders from 150,000 VND</span></div>'
                    '<div class="dl"><span class="k">Discount</span><span class="v">20,000 VND, on the food subtotal only</span></div>'
                    '<div class="dl"><span class="k">Minimum order</span><span class="v">150,000 ₫</span></div>'
                    '<div class="dl"><span class="k">Valid</span><span class="v">01/11/2026 to 30/11/2026</span></div>'
                    '<div class="dl"><span class="k">Used</span><span class="v">2 of 200 (once per customer)</span></div></div>'
                    '<div style="display:flex"><span class="btn primary" style="margin-right:10px">Edit</span><span class="btn danger" style="margin-right:10px">Deactivate</span>'
                    '<span class="btn" style="color:#1D5FA8">All vouchers</span></div>'))
    return page("UC15 Manage Vouchers · screens (author 523C0007)",
                "Admin flow, from the SSD: listVouchers, createVoucher, updateVoucher, activateVoucher, deactivateVoucher, deleteVoucher. Each frame is 1280 px wide.", S)


# ----------------------------------------------------------------------------- UC10 Deliver an Order (523C0001)
def uc10():
    shp = ("Huynh Van Minh", "Shipper", ["My deliveries"])
    S = []
    board = ('<h1 class="t">Deliveries · SaigonBite Hub District 1</h1>'
             '<p class="sub">Huynh Van Minh · today: 3 delivered, 0 failed, <b>410,000 ₫ cash to hand in</b> at the end of the shift.<span class="uc">UC10 Deliver an Order · 523C0001</span></p>'
             '<div class="grid"><div class="col"><h2 class="t">My open deliveries (2)</h2>'
             '<div class="card" style="margin-bottom:16px"><div style="display:flex;justify-content:space-between"><b>Order #175 · Le Hoang Cuong</b><span class="badge blue">PickedUp</span></div>'
             '<p style="margin:6px 0">18 Phan Xich Long, Phu Nhuan · 5.5 km</p><p style="margin:0 0 12px">Collect 130,000 ₫ in cash</p>'
             '<div style="display:flex"><span class="btn accent sm" style="margin-right:10px">Delivered</span>'
             '<span class="input" style="margin-right:10px;padding:5px 10px;font-size:13px">Customer did not answer for 10 minutes ▾</span><span class="btn danger sm">Report failure</span></div></div>'
             '<div class="card"><div style="display:flex;justify-content:space-between"><b>Order #178 · Vo Minh Em</b><span class="badge grey">Assigned</span></div>'
             '<p style="margin:6px 0">9 Cong Hoa, Tan Binh · 7.8 km</p><p style="margin:0 0 12px">Paid online (Card)</p><span class="btn primary sm">Picked up from the hub</span></div></div>'
             '<div class="gap"></div><div class="col"><h2 class="t">Ready for pickup (2)</h2>'
             '<div class="card" style="margin-bottom:12px;display:flex;justify-content:space-between;align-items:center"><span><b>#173</b> · Quan 3 · 2.8 km · ready 10:50</span><span class="btn primary sm">Take it</span></div>'
             '<div class="card" style="display:flex;justify-content:space-between;align-items:center"><span><b>#174</b> · Quan 1 · 1.5 km · ready 10:56</span><span class="btn primary sm">Take it</span></div></div></div>')
    S.append(screen("uc10-1-shipper-board", "UC10", 1, "Shipper board", "viewReadyOrders() · acceptOrder(orderId) · pickUp(deliveryId) · reportFailure(id, reason)", "523C0001", *shp, board, tag_blue=True))
    complete = ('<h1 class="t">Confirm delivery of order #175</h1><p class="sub"><span class="uc" style="margin:0">UC10 Deliver an Order · 523C0001</span></p>'
                '<div class="card" style="width:520px"><p style="margin:0 0 6px"><b>Le Hoang Cuong</b> · 18 Phan Xich Long, Phu Nhuan</p>'
                '<ul style="margin:0 0 16px;font-size:13px"><li>1 × Chicken pho</li><li>1 × Chicken banh mi</li></ul>'
                '<div class="field"><label>Cash collected (VND)</label><div class="input">130000</div></div>'
                '<p class="small" style="margin:0 0 16px">The order total is <b>130,000 ₫</b>. Enter the exact amount you received.</p>'
                '<span class="btn accent">Confirm delivered</span><span style="margin-left:16px;color:#1D5FA8">Back</span></div>')
    S.append(screen("uc10-2-confirm-delivery", "UC10", 2, "Confirm delivery: enter the cash", "confirmDelivered(deliveryId, cashCollected)", "523C0001", *shp, complete, tag_blue=True))
    wrong = complete.replace('<h1 class="t">', '<div class="alert err">Cash collected must equal the order total of 130,000 VND.</div><h1 class="t">').replace(">130000<", ">125000<")
    S.append(screen("uc10-3-wrong-cash", "UC10", 3, "Wrong cash amount is refused", "confirmDelivered(deliveryId, cashCollected) [cash ≠ total]", "523C0001", *shp, wrong, tag_blue=True))
    return page("UC10 Deliver an Order · screens (author 523C0001)",
                "Shipper flow, from the SSD: viewReadyOrders → acceptOrder → pickUp → confirmDelivered or reportFailure. Each frame is 1280 px wide.", S)


# ----------------------------------------------------------------------------- UC16 Management Reports (523C0001)
def uc16():
    mgr = ("Vu Duc Vinh", "Manager", ["Reports"])
    sales = [("SaigonBite Hub District 1", 43, 5770000, 1060000, 97500, 120000, 6852500), ("SaigonBite Hub Binh Thanh", 29, 2165000, 540000, 70000, 60000, 2695000),
             ("SaigonBite Hub District 7", 18, 1750000, 370000, 115000, 20000, 2025000)]
    tot = [sum(r[i] for r in sales) for i in range(1, 7)]

    def srow(n, d, f, fee, disc, sur, rev, bold=False):
        b = ' style="font-weight:700"' if bold else ""
        return (f'<tr{b}><td>{n}</td><td class="r">{d}</td><td class="r">{vnd(f)}</td><td class="r">{vnd(fee)}</td><td class="r">−{vnd(disc)}</td>'
                f'<td class="r">{vnd(sur)}</td><td class="r">{vnd(rev)}</td><td class="r">{vnd(rev // d)}</td></tr>')
    srows = "".join(srow(*r) for r in sales) + srow("All hubs", *tot, bold=True)
    body = ('<h1 class="t">Management reports</h1><p class="sub"><span class="uc" style="margin:0">UC16 Produce Management Reports · 523C0001</span></p>'
            '<div class="card filters" style="margin-bottom:24px"><div class="field"><label>From</label><div class="input">22/10/2026</div></div>'
            '<div class="field"><label>To</label><div class="input">12/11/2026</div></div><div class="field"><label>Hub</label><div class="input" style="width:240px">All hubs ▾</div></div>'
            '<span class="btn primary">Show reports</span></div>'
            '<div class="grid" style="margin-bottom:28px">'
            f'<div class="card kpi"><div class="k">Revenue</div><div class="v">{vnd(tot[5])}</div></div><div class="gap"></div>'
            f'<div class="card kpi"><div class="k">Delivered orders</div><div class="v">{tot[0]}</div></div><div class="gap"></div>'
            f'<div class="card kpi"><div class="k">Average order</div><div class="v">{vnd(tot[5] // tot[0])}</div></div><div class="gap"></div>'
            '<div class="card kpi"><div class="k">Delivered within 40 min</div><div class="v">36%</div></div></div>'
            '<h2 class="t">1. Sales</h2><table class="t" style="margin-bottom:28px"><tr><th>Hub</th><th class="r">Delivered</th><th class="r">Food sales</th><th class="r">Delivery fees</th>'
            f'<th class="r">Discounts</th><th class="r">Surcharges</th><th class="r">Revenue</th><th class="r">Avg order</th></tr>{srows}</table>'
            '<h2 class="t">2. Hub workload</h2><table class="t" style="margin-bottom:28px"><tr><th>Hub</th><th class="r">Capacity</th><th class="r">Orders placed</th><th class="r">At peak hours</th><th class="r">Busiest day</th><th class="r">Rejected</th><th class="r">Cancelled</th></tr>'
            '<tr><td>SaigonBite Hub District 1</td><td class="r">10</td><td class="r">55</td><td class="r">47 (85%)</td><td class="r">7</td><td class="r">0 (0%)</td><td class="r">1</td></tr>'
            '<tr><td>SaigonBite Hub Binh Thanh</td><td class="r">8</td><td class="r">42</td><td class="r">38 (90%)</td><td class="r">9</td><td class="r">1 (2%)</td><td class="r">1</td></tr>'
            '<tr><td>SaigonBite Hub District 7</td><td class="r">6</td><td class="r">19</td><td class="r">17 (89%)</td><td class="r">4</td><td class="r">1 (5%)</td><td class="r">0</td></tr></table>'
            '<h2 class="t">3. Delivery performance</h2><table class="t" style="margin-bottom:28px"><tr><th>Hub</th><th class="r">Delivered</th><th class="r">Failed</th><th class="r">Avg order-to-door</th><th class="r">Within 40 min</th><th class="r">Avg wait for shipper</th></tr>'
            '<tr><td>SaigonBite Hub District 1</td><td class="r">43</td><td class="r">2 (4%)</td><td class="r">42.3 min</td><td class="r">15 (35%)</td><td class="r">4.9 min</td></tr>'
            '<tr><td>SaigonBite Hub Binh Thanh</td><td class="r">29</td><td class="r">3 (9%)</td><td class="r">49.8 min</td><td class="r">4 (14%)</td><td class="r">6.2 min</td></tr>'
            '<tr><td>SaigonBite Hub District 7</td><td class="r">18</td><td class="r">0 (0%)</td><td class="r">39.2 min</td><td class="r">9 (50%)</td><td class="r">4.6 min</td></tr></table>'
            '<h2 class="t">Best-selling items</h2><table class="t" style="width:640px"><tr><th>Item</th><th>Brand</th><th class="r">Quantity</th><th class="r">Sales</th></tr>'
            '<tr><td>Broken rice with grilled pork</td><td>Com Tam Co Ba</td><td class="r">25</td><td class="r">1,375,000 ₫</td></tr>'
            '<tr><td>Chicken salad</td><td>Green Bowl</td><td class="r">25</td><td class="r">1,750,000 ₫</td></tr>'
            '<tr><td>Rare beef pho</td><td>Pho Saigon</td><td class="r">25</td><td class="r">1,625,000 ₫</td></tr>'
            '<tr><td>Peach tea</td><td>Green Bowl</td><td class="r">23</td><td class="r">690,000 ₫</td></tr></table>')
    return page("UC16 Produce Management Reports · screen (author 523C0001)",
                "Manager flow, from the SSD: openReports / requestReports(fromDate, toDate, hubId). One long frame, 1280 px wide.",
                [screen("uc16-1-reports", "UC16", 1, "Management reports", "requestReports(fromDate, toDate, hubId)", "523C0001", *mgr, body, tag_blue=True)])


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    pages = {"uc03.html": uc03(), "uc15.html": uc15(), "uc10.html": uc10(), "uc16.html": uc16()}
    for name, html in pages.items():
        (OUT / name).write_text(html, encoding="utf-8")
        print("wrote", OUT / name, f"({len(html) // 1024} KB)")


if __name__ == "__main__":
    main()
