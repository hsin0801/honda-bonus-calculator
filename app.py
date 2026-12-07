import streamlit as st
import pandas as pd
import math

st.set_page_config(
    page_title="2026年12月 Honda 銷售條件試算",
    page_icon="🚗",
    layout="centered"
)

st.markdown("""
<style>
.stApp { background-color: #f7f7f7; }
.honda-header {
    background: linear-gradient(135deg, #cc0000 0%, #990000 100%);
    color: white;
    padding: 20px 28px 16px 28px;
    border-radius: 14px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 18px;
}
.honda-logo { height: 56px; width: auto; flex-shrink: 0; }
@media (max-width: 540px) { .honda-logo { height: 42px; } .honda-header { gap: 12px; padding: 16px 18px; } }
.honda-header h1 { color: white; font-size: 22px; font-weight: 700; margin: 0 0 4px 0; }
.honda-header p  { color: rgba(255,255,255,0.8); font-size: 12px; margin: 0; }
.metric-row { display: flex; gap: 10px; margin: 14px 0; flex-wrap: wrap; }
.metric-card {
    flex: 1; min-width: 130px;
    background: white;
    border-radius: 12px;
    padding: 12px 14px;
    border: 1px solid #ebebeb;
    box-shadow: 0 1px 4px rgba(0,0,0,0.06);
    text-align: center;
}
.metric-card .m-label { font-size: 10px; color: #999; margin-bottom: 5px; }
.metric-card .m-value { font-size: 20px; font-weight: 700; color: #cc0000; }
.metric-card .m-sub   { font-size: 10px; color: #aaa; margin-top: 3px; }
.metric-card.best { border-color: #cc0000; background: #fff8f8; }
.metric-card.htw  { border-color: #2196f3; background: #f0f7ff; }
.metric-card.htw .m-value { color: #1565c0; }
.section-label {
    font-size: 13px; font-weight: 700; color: #333;
    margin: 14px 0 8px 0; padding-left: 10px;
    border-left: 3px solid #cc0000;
}
.htw-box {
    background: #e3f2fd;
    border: 1px solid #90caf9;
    border-radius: 10px;
    padding: 10px 14px;
    margin: 6px 0;
    font-size: 12px;
    color: #1565c0;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding-top: 1.5rem !important; }
</style>
""", unsafe_allow_html=True)

# ── 頂部標題 ─────────────────────────────────────────────
LOGO_B64 = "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"

st.markdown(f"""
<div class="honda-header">
  <img class="honda-logo" src="data:image/png;base64,{LOGO_B64}" alt="Honda">
  <div>
    <h1>2026年12月 Honda 銷售條件試算</h1>
    <p>內促 ＋ SP銷售支援金 ＋ HTW銷售顧問獎勵 ＋ 備註獎勵　｜　領牌期間 2026/12/01–12/31</p>
  </div>
</div>
""", unsafe_allow_html=True)

# ── 篩選器 ───────────────────────────────────────────────
col1, col2 = st.columns(2)
with col1:
    tier = st.radio(
        "① 各車型銷售台數（內促門檻）",
        ["1～3 台", "4 台以上"],
        horizontal=True,
        index=1
    )
    note1_option = st.radio(
        "③ 上月首年車體續保率（備註1，取11月成績）",
        ["60% 以上 → +7,000", "低於 60% → +3,000", "無母數（一年以下）→ +5,000", "無母數（一年以上）→ +3,000"]
    )
with col2:
    total_sales = st.radio(
        "② HTW 本月全車系領牌台數（不含 PRELUDE）",
        ["1台", "2台", "3台", "4台以上"],
        horizontal=True,
        index=3
    )
    crvs_tier = st.radio(
        "⑦ 11–12月 CR-V e:HEV S 販售台數（內促 = 車價 × %）",
        ["1台（3.5%）", "2台（4%）", "3台以上（4.5%）"],
        horizontal=True,
        index=2
    )

# ── HTW（依台數計算單台獎金）─────────────────────────────
htw_hev_map = {"1台":8000, "2台":9000, "3台":11000, "4台以上":12000}
htw_hev   = htw_hev_map[total_sales]   # 國產電油
htw_other = 5000                        # 國產汽油＋進口
st.markdown(f'<div class="htw-box">📊 HTW 單台獎金（{total_sales}）　｜　國產電油（HR-V e:HEV、FIT e:HEV、CR-V e:HEV）<strong>${htw_hev:,}</strong>/台　｜　國產汽油＋進口（HR-V S、FIT Home、CR-V VTi-S/S、ZR-V、CIVIC）<strong>${htw_other:,}</strong>/台　｜　PRELUDE 不計</div>', unsafe_allow_html=True)

# ── 備註1 ────────────────────────────────────────────────
note1_map = {
    "60% 以上 → +7,000":        7000,
    "低於 60% → +3,000":        3000,
    "無母數（一年以下）→ +5,000": 5000,
    "無母數（一年以上）→ +3,000": 3000,
}
note1 = note1_map[note1_option]

# ── 備註3／4／5 ──────────────────────────────────────────
note3_option = st.select_slider(
    "④ 備註3：本月現訂交台數（每台加給）",
    options=["未達3台（無）", "3台（+3,000/台）", "5台（+4,000/台）", "7台以上（+5,000/台）"],
    value="7台以上（+5,000/台）"
)
note3_map = {"未達3台（無）":0, "3台（+3,000/台）":3000, "5台（+4,000/台）":4000, "7台以上（+5,000/台）":5000}
n3_all = note3_map[note3_option]

n3_stock_on = st.toggle(
    "　 備註3：CR-V e:HEV S 為12月前庫存（再 +3,000/台）",
    value=True,
    help="販售12月前庫存 CR-V e:HEV S，每台再+3,000"
)

note5_on = st.toggle(
        "⑥ 備註5：所屬課為庫存 CR-V e:HEV S 前二課（每台 +2,000）",
        value=False,
        help="12月前庫存 CR-V e:HEV S 銷售3台以上的課，銷售最多的前二課，課員每台12月現訂交+2,000"
    )

note4_option = st.radio(
    "⑤ 備註4：法人達成率（需本人12月販售5台以上，CR-V 現訂交每台加給；直販車不計）",
    ["達成率110%（CR-V +10,000/台）", "達成率100%（CR-V +5,000/台）", "未達成（無）"],
    horizontal=True,
    index=1
)
n4_crv = {"達成率110%（CR-V +10,000/台）":10000, "達成率100%（CR-V +5,000/台）":5000, "未達成（無）":0}[note4_option]
n5_all = 2000 if note5_on else 0

is_high = (tier == "4 台以上")

def floor100(val):
    """無條件刪去到百位數"""
    return math.floor(val / 100) * 100

CIVIC_PRICE = 1289000
CRVS_PRICE  = 1229000
civic_neicu = floor100(CIVIC_PRICE * 0.02)
crvs_rate   = {"1台（3.5%）":0.035, "2台（4%）":0.04, "3台以上（4.5%）":0.045}[crvs_tier]
crvs_neicu  = floor100(CRVS_PRICE * crvs_rate)

# ── 車型資料 ─────────────────────────────────────────────
# htw: "hev"=國產電油 / "other"=國產汽油＋進口 / None=不計（PRELUDE）
# CR-V e:HEV S 內促 = 車價 × 3.5%/4%/4.5%（依11–12月販售台數），不加備註1
car_data = [
    {"section":"PRELUDE","model":"e:HEV 26'年","nL":10000,"nH":10000,"sp":0,    "sp_note":"無",              "htw":None,   "is_crv":False,"crv_s":False},
    {"section":"CIVIC",  "model":"e:HEV",       "nL":civic_neicu,"nH":civic_neicu,"sp":0,"sp_note":"上市後無",  "htw":"other","is_crv":False,"crv_s":False},
    {"section":"ZR-V",   "model":"e:HEV 26'年","nL":10000,"nH":15000,"sp":6000, "sp_note":"B案",             "htw":"other","is_crv":False,"crv_s":False},
    {"section":"HR-V",   "model":"S",          "nL":19000,"nH":21000,"sp":17000,"sp_note":"E案",             "htw":"other","is_crv":False,"crv_s":False},
    {"section":"HR-V",   "model":"e:HEV S",    "nL":23000,"nH":25000,"sp":22000,"sp_note":"E案",             "htw":"hev",  "is_crv":False,"crv_s":False},
    {"section":"HR-V",   "model":"e:HEV P",    "nL":25000,"nH":27000,"sp":42000,"sp_note":"E案",             "htw":"hev",  "is_crv":False,"crv_s":False},
    {"section":"FIT",    "model":"Home",       "nL":37000,"nH":37000,"sp":14000,"sp_note":"D案",             "htw":"other","is_crv":False,"crv_s":False},
    {"section":"FIT",    "model":"e:HEV",      "nL":41000,"nH":41000,"sp":25000,"sp_note":"D案",             "htw":"hev",  "is_crv":False,"crv_s":False},
    {"section":"CR-V",   "model":"e:HEV S",    "nL":crvs_neicu,"nH":crvs_neicu,"sp":32000,"sp_note":"E案",             "htw":"hev",  "is_crv":True, "crv_s":True},
    {"section":"CR-V",   "model":"e:HEV P",    "nL":30000,"nH":32000,"sp":29000,"sp_note":"C案",             "htw":"hev",  "is_crv":True, "crv_s":False},
    {"section":"CR-V",   "model":"VTi-S / S",  "nL":15000,"nH":15000,"sp":0,    "sp_note":"延長保固（無現金）","htw":"other","is_crv":True, "crv_s":False},
]

def calc(car):
    neicu = car["nH"] if is_high else car["nL"]
    neicu = neicu or 0
    htw_val = 0 if car["htw"] is None else (htw_hev if car["htw"] == "hev" else htw_other)
    n1 = 0 if car["crv_s"] else note1   # CR-V e:HEV S 不加備註1
    n3 = n3_all + (3000 if (car["crv_s"] and n3_stock_on and n3_all > 0) else 0)
    n4 = n4_crv if car["is_crv"] else 0
    n5 = n5_all
    if car["section"] == "PRELUDE":      # PRELUDE 不算任何備註
        n1 = n3 = n4 = n5 = 0
    total = neicu + car["sp"] + htw_val + n1 + n3 + n4 + n5
    return neicu, htw_val, n1, n3, n4, n5, total

totals, rows = [], []
for car in car_data:
    neicu, htw_val, n1, n3, n4, n5, total = calc(car)
    totals.append(total)
    if car["crv_s"]:
        neicu_label = f"${neicu:,}（{crvs_rate*100:g}%）"
    elif car["section"] == "CIVIC":
        neicu_label = f"${neicu:,}（2%）"
    else:
        neicu_label = f"${neicu:,}"
    rows.append({
        "車系":            car["section"],
        "車型":            car["model"],
        "內促":            neicu_label,
        "SP最高現金":      f"${car['sp']:,}（{car['sp_note']}）",
        "HTW":             "—（PRELUDE不計）" if car["htw"] is None else f"${htw_val:,}",
        "備註1":           f"+${n1:,}" if n1 else "—（不計）",
        "備註3":           f"+${n3:,}" if n3 else "—",
        "備註4":           f"+${n4:,}" if n4 else "—",
        "備註5":           f"+${n5:,}" if n5 else "—",
        "每台合計（最高）": f"${total:,}",
    })

max_total = max(totals)
max_car   = car_data[totals.index(max_total)]

# ── 指標卡片 ─────────────────────────────────────────────
st.markdown(f"""
<div class="metric-row">
  <div class="metric-card htw">
    <div class="m-label">HTW 國產電油</div>
    <div class="m-value">${htw_hev:,}</div>
    <div class="m-sub">{total_sales}</div>
  </div>
  <div class="metric-card htw">
    <div class="m-label">HTW 汽油/進口</div>
    <div class="m-value">${htw_other:,}</div>
    <div class="m-sub">固定</div>
  </div>
  <div class="metric-card">
    <div class="m-label">備註1 每台加給</div>
    <div class="m-value">+${note1:,}</div>
    <div class="m-sub">{note1_option.split(' →')[0]}</div>
  </div>
  <div class="metric-card best">
    <div class="m-label">🏆 本月最高獎金車型</div>
    <div class="m-value">${max_total:,}</div>
    <div class="m-sub">{max_car['section']} {max_car['model']}</div>
  </div>
</div>
""", unsafe_allow_html=True)

# ── 明細表格 ─────────────────────────────────────────────
st.markdown('<div class="section-label">各車型每台獎金明細</div>', unsafe_allow_html=True)
df = pd.DataFrame(rows)

# 用 HTML 表格，手機左右滑動時「車系／車型」也會固定
import html as _html
TABLE_CSS = """<style>
.bt-wrap{overflow-x:auto;-webkit-overflow-scrolling:touch;border:1px solid #e6e6e6;border-radius:10px;background:#fff;margin-bottom:12px}
.bt{border-collapse:separate;border-spacing:0;font-size:13px;white-space:nowrap;width:100%}
.bt th,.bt td{padding:8px 10px;border-bottom:1px solid #f0f0f0;text-align:left;background:#fff}
.bt th{background:#fafafa;color:#666;font-weight:600}
.bt .s1,.bt .s2{position:sticky;z-index:2;box-sizing:border-box}
.bt .s1{left:0;width:80px;min-width:80px;max-width:80px}
.bt .s2{left:80px;width:100px;min-width:100px;max-width:100px;box-shadow:2px 0 4px rgba(0,0,0,0.08);overflow:hidden;text-overflow:ellipsis}
.bt th.s1,.bt th.s2{z-index:3;background:#fafafa}
.bt tr.best td{background:#fff0f0;color:#cc0000;font-weight:700}
.bt tr:last-child td{border-bottom:none}
</style>"""

def render_table(df_in):
    cols = list(df_in.columns)
    cls = lambda i: ' class="s1"' if i == 0 else (' class="s2"' if i == 1 else "")
    head = "".join(f"<th{cls(i)}>{_html.escape(str(c))}</th>" for i, c in enumerate(cols))
    body = ""
    for _, row in df_in.iterrows():
        best = int(row["每台合計（最高）"].replace("$", "").replace(",", "")) == max_total
        tds = "".join(f"<td{cls(i)}>{_html.escape(str(row[c]))}</td>" for i, c in enumerate(cols))
        body += f'<tr class="best">{tds}</tr>' if best else f"<tr>{tds}</tr>"
    return f'{TABLE_CSS}<div class="bt-wrap"><table class="bt"><thead><tr>{head}</tr></thead><tbody>{body}</tbody></table></div>'

st.markdown(render_table(df), unsafe_allow_html=True)

# ── 計算式展開 ────────────────────────────────────────────
with st.expander("📋 查看各車型詳細計算式"):
    for car, total in zip(car_data, totals):
        neicu, htw_val, n1, n3, n4, n5, _ = calc(car)
        color = "#cc0000" if total == max_total else "#333"
        bold  = "700" if total == max_total else "400"
        parts = []
        if car["crv_s"]:
            parts.append(f"內促 ${neicu:,}（車價${CRVS_PRICE:,}×{crvs_rate*100:g}%↓百位）")
        elif car["section"] == "CIVIC":
            parts.append(f"內促 ${neicu:,}（車價${CIVIC_PRICE:,}×2%↓百位）")
        else:
            parts.append(f"內促 ${neicu:,}")
        parts += [f"SP ${car['sp']:,}", "HTW不計" if car["htw"] is None else f"HTW ${htw_val:,}"]
        if n1: parts.append(f"備1 ${n1:,}")
        if n3: parts.append(f"備3 ${n3:,}")
        if n4: parts.append(f"備4 ${n4:,}")
        if n5: parts.append(f"備5 ${n5:,}")
        st.markdown(
            f"<span style='color:{color};font-weight:{bold}'>**{car['section']} {car['model']}**　"
            + " ＋ ".join(parts) + f" ＝ **${total:,}**</span>",
            unsafe_allow_html=True
        )

st.markdown("---")
st.caption("※ HTW：依12月全車系領牌台數（不含PRELUDE）計算單台獎金。國產電油 1台$8,000／2台$9,000／3台$11,000／4台以上$12,000；國產汽油＋進口每台$5,000。")
st.caption("※ SP 取各方案最高現金選項。CR-V VTi-S/S 本月僅延長保固（無現金）；CIVIC 上市後 SP 為 0；PRELUDE 無。")
st.caption("※ 內促：CIVIC 以車價 $1,289,000 × 2% 計算；CR-V e:HEV S 以車價 $1,229,000 × 3.5%／4%／4.5%（11–12月販售1台／2台／3台以上）計算，皆無條件刪去到百位數。")
st.caption("※ 備註1 取2026年11月成績（CR-V e:HEV S 不適用）。ZR-V 另有乙式保險 +$3,000（未含於本表）。")
st.caption("※ 備註2：12/6前以第4台內促計算。")
st.caption("※ 備註3：現訂交3台以上 $3,000/台、5台 $4,000/台、7台 $5,000/台。販售12月前庫存 CR-V e:HEV S 每台再 +$3,000。")
st.caption("※ 備註4：法人達成率100%且本人販售5台以上，CR-V 現訂交每台 +$5,000；達成率110% 每台 +$10,000（直販車不計）。")
st.caption("※ 備註5：12月前庫存 CR-V e:HEV S 銷售3台以上的課，銷售最多的前二課，課員每台12月現訂交 +$2,000。")
st.caption("※ 備註6：12月不留庫存，每留1台庫存，內促／直販車每台 -$2,000（未含於本表）。")
st.caption("※ PRELUDE 不計任何備註獎勵。")
st.caption("※ 本試算表僅供參考，實際獎金依 Honda Taiwan 官方公告為準。")
