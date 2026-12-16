import math
import streamlit as st

st.set_page_config(
    page_title="حاسبة المنظومات الشمسية",
    page_icon="☀️",
    layout="wide",
)

# تنسيق RTL عربي ومظهر نظيف متوافق مع Streamlit
st.markdown(
    """
    <style>
        .stApp {
            direction: rtl;
            text-align: right;
        }
        .main-header {
            background: linear-gradient(135deg, #0f4c81, #093256);
            color: #ffffff;
            padding: 20px 24px;
            border-radius: 12px;
            margin-bottom: 18px;
        }
        .main-header h1 {
            margin: 0 0 6px 0;
            font-size: 1.55rem;
            color: #ffffff;
        }
        .main-header p {
            margin: 0;
            font-size: 0.92rem;
            opacity: 0.92;
        }
        .note-box {
            background-color: #f0f9ff;
            border-right: 4px solid #0284c7;
            padding: 12px 16px;
            border-radius: 8px;
            color: #0c4a6e;
            margin-top: 12px;
            font-size: 0.92rem;
        }
        div[data-testid="stMetric"] {
            background-color: #f8fafc;
            border: 1px solid #e2e8f0;
            padding: 12px 14px;
            border-radius: 10px;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

CONSTANTS = {
    "voltage": 230,
    "battery_factor": 0.285,
    "sun_hours": 9,
    "loss_factor": 0.9,
    "panel_watts": 640,
    "panel_price": 175,
    "max_panels_per_string": 9,
    "dc_accessory_per_string": 30,  # قاطع 5$ + 2 MC4 (2$) + فيوز 3$ + أنابيب 20m (20$)
    "dc_wire_meters_per_string": 40,
    "ac_board_price": 24,  # قاطع 60A (6$) + 2 حماية ذكية (18$)
    "earthing_price": 160,  # وتد 20$ + سلك 30m (100$) + مادة 20$ + أجور 20$
}


def distribute_panels_equal(target_panels: int, is_hv: bool) -> dict:
    if target_panels <= 0:
        return {"panels": 0, "strings": 0, "per_string": 0}

    if is_hv and target_panels >= 32:
        panels = target_panels
        strings = math.ceil(panels / 16)
        while panels % strings != 0:
            panels += 1
            strings = math.ceil(panels / 16)
        return {"panels": panels, "strings": strings, "per_string": panels // strings}

    panels = target_panels
    strings = math.ceil(panels / CONSTANTS["max_panels_per_string"])
    while panels % strings != 0:
        panels += 1
        strings = math.ceil(panels / CONSTANTS["max_panels_per_string"])

    return {"panels": panels, "strings": strings, "per_string": panels // strings}


def select_inverter(peak_kw_with_margin: float, is_economy: bool, is_hv: bool) -> dict:
    if is_hv:
        if peak_kw_with_margin <= 32:
            return {"name": "Deye HV 30kW Three-Phase Hybrid", "price": 3800}
        return {"name": "Deye HV 50kW Three-Phase Hybrid", "price": 5200}

    if peak_kw_with_margin <= 6.5:
        if is_economy:
            return {"name": "Growatt Hybrid 6kW (اقتصادي)", "price": 950}
        return {"name": "Deye / Solis Hybrid 6kW", "price": 1350}

    if peak_kw_with_margin <= 8.5:
        return {"name": "Deye / Solis Hybrid 8kW", "price": 1550}

    if peak_kw_with_margin <= 11.5:
        if is_economy:
            return {"name": "Growatt Hybrid 10kW (اقتصادي)", "price": 1100}
        return {"name": "Deye Hybrid 10kW", "price": 1750}

    if peak_kw_with_margin <= 14.5:
        return {"name": "Deye Hybrid 12kW Single Phase", "price": 1900}

    num_units = math.ceil(peak_kw_with_margin / 10)
    unit_price = 1750
    return {
        "name": f"ربط {num_units} عواكس Deye 10kW بالتوازي ({num_units * 10}kW)",
        "price": num_units * unit_price,
    }


def select_battery_bank(required_kwh: float, is_hv: bool) -> dict:
    if required_kwh <= 0:
        return {"name": "بدون بطاريات", "total_kwh": 0.0, "price": 0}

    if is_hv:
        if required_kwh <= 116:
            return {"name": "AOKLY HV Battery Rack (115 kWh + BMS)", "total_kwh": 115.0, "price": 14100}
        return {"name": "Deye / BICODI HV Battery Cabinet (120 kWh + BMS)", "total_kwh": 120.0, "price": 15200}

    if required_kwh <= 10.5:
        return {"name": "1 بطارية AOKLY سعة 10.24 kWh", "total_kwh": 10.24, "price": 1390}
    if required_kwh <= 12.5:
        return {"name": "1 بطارية BICODI سعة 12 kWh", "total_kwh": 12.0, "price": 1400}
    if required_kwh <= 18:
        return {"name": "1 بطارية BICODI سعة 17.66 kWh", "total_kwh": 17.66, "price": 2100}
    if required_kwh <= 24.5:
        return {"name": "2 بطارية BICODI سعة 12 kWh (الإجمالي 24 kWh)", "total_kwh": 24.0, "price": 2800}
    if required_kwh <= 36:
        return {"name": "2 بطارية BICODI سعة 17.66 kWh (الإجمالي 35.32 kWh)", "total_kwh": 35.32, "price": 4200}
    if required_kwh <= 46:
        return {"name": "3 بطاريات AOKLY سعة 15 kWh (الإجمالي 45 kWh)", "total_kwh": 45.0, "price": 5100}
    if required_kwh <= 54:
        return {"name": "3 بطاريات BICODI سعة 17.66 kWh (الإجمالي 52.98 kWh)", "total_kwh": 52.98, "price": 6300}

    count = math.ceil(required_kwh / 17.66)
    return {
        "name": f"{count} بطاريات BICODI سعة 17.66 kWh",
        "total_kwh": round(count * 17.66, 2),
        "price": count * 2100,
    }


st.markdown(
    """
    <div class="main-header">
        <h1>☀️ حاسبة المنظومات الشمسية المتكاملة</h1>
        <p>لوح 640W ($175) • حد أقصى 9 ألواح للسلسلة مع مساواة الألواح • ملحقات DC ($30/سلسلة) • بورد AC ($24) • تأريض ($160)</p>
    </div>
    """,
    unsafe_allow_html=True,
)

st.subheader("1. معطيات طلب الزبون")
c1, c2, c3, c4 = st.columns(4)
with c1:
    day_amps = st.number_input("الحمل النهاري (أمبير)", min_value=0.0, value=25.0, step=1.0)
with c2:
    night_amps = st.number_input("الحمل الليلي (أمبير)", min_value=0.0, value=15.0, step=1.0)
with c3:
    night_hours = st.number_input("ساعات التشغيل الليلي", min_value=0.0, value=4.0, step=0.5)
with c4:
    charge_mode = st.selectbox("طريقة الشحن", ["ألواح + شبكة وطنية", "ألواح فقط"])

opt1, opt2 = st.columns(2)
with opt1:
    is_economy = st.checkbox("منظومة اقتصادية (Growatt عند التوفر)", value=False)
with opt2:
    is_hv = st.checkbox("نظام جهد عالي (High Voltage)", value=False)

# الحسابات
battery_kwh = round(night_amps * CONSTANTS["battery_factor"] * night_hours, 2)
battery = select_battery_bank(battery_kwh, is_hv)

day_kw = round((day_amps * CONSTANTS["voltage"]) / 1000, 2)
inverter_margin_kw = round(day_kw * 1.2, 2)
inverter = select_inverter(inverter_margin_kw, is_economy, is_hv)

charging_kw = battery_kwh / CONSTANTS["sun_hours"]
continuous_kw = day_kw + charging_kw
required_kwp = continuous_kw / CONSTANTS["loss_factor"]
raw_panels = math.ceil((required_kwp * 1000) / CONSTANTS["panel_watts"])
array_plan = distribute_panels_equal(raw_panels, is_hv)
actual_kwp = round((array_plan["panels"] * CONSTANTS["panel_watts"]) / 1000, 2)

panels_cost = array_plan["panels"] * CONSTANTS["panel_price"]
dc_cost = array_plan["strings"] * CONSTANTS["dc_accessory_per_string"]
total_dc_meters = array_plan["strings"] * CONSTANTS["dc_wire_meters_per_string"]
total_cost = (
    inverter["price"]
    + battery["price"]
    + panels_cost
    + dc_cost
    + CONSTANTS["ac_board_price"]
    + CONSTANTS["earthing_price"]
)

st.divider()
st.subheader("2. نتائج التحليل الفني وكشف التكلفة (بدون أجور النصب)")

m1, m2, m3, m4 = st.columns(4)
m1.metric("الطاقة الليلية المطلوبة", f"{battery_kwh} kWh")
m2.metric("الحمل النهاري (مع 20% أمان)", f"{day_kw} kW ({inverter_margin_kw} kW)")
m3.metric("عدد الألواح (640W)", f"{array_plan['panels']} لوح ({actual_kwp} kWp)")
m4.metric("توزيع السلاسل", f"{array_plan['strings']} × {array_plan['per_string']} ألواح")

rows = [
    {"الفقرة": "العاكس (Inverter)", "المواصفات والتفاصيل": inverter["name"], "التكلفة ($)": f"${inverter['price']:,}"},
    {"الفقرة": "بنك البطاريات", "المواصفات والتفاصيل": battery["name"], "التكلفة ($)": f"${battery['price']:,}"},
    {
        "الفقرة": "الألواح والهياكل",
        "المواصفات والتفاصيل": f"{array_plan['panels']} لوح 640W (${CONSTANTS['panel_price']} × {array_plan['panels']}) — موزعة {array_plan['strings']} سلاسل × {array_plan['per_string']} ألواح",
        "التكلفة ($)": f"${panels_cost:,}",
    },
    {
        "الفقرة": "ملحقات الـ DC والقواطع",
        "المواصفات والتفاصيل": f"{array_plan['strings']} سلاسل × ${CONSTANTS['dc_accessory_per_string']} (يشمل {total_dc_meters}m أسلاك DC + قواطع + MC4 + فيوز + أنابيب)",
        "التكلفة ($)": f"${dc_cost:,}",
    },
    {
        "الفقرة": "بورد الـ AC والتوزيع",
        "المواصفات والتفاصيل": "قاطع 60A ($6) + 2 جوزة حماية ذكية ($18)",
        "التكلفة ($)": f"${CONSTANTS['ac_board_price']:,}",
    },
    {
        "الفقرة": "منظومة التأريض الشاملة",
        "المواصفات والتفاصيل": "وتد نحاسي ($20) + سلك 30m ($100) + مادة تأريض ($20) + أجور ($20)",
        "التكلفة ($)": f"${CONSTANTS['earthing_price']:,}",
    },
    {
        "الفقرة": "الإجمالي النهائي (عدا أجور النصب)",
        "المواصفات والتفاصيل": f"طريقة الشحن: {charge_mode}",
        "التكلفة ($)": f"${total_cost:,}",
    },
]

st.table(rows)

st.markdown(
    f"""
    <div class="note-box">
        تم الحساب وفق 9 ساعات إشعاع شمسي ومعامل فقد 10% مع ضمان مساواة عدد الألواح في جميع السلاسل ({array_plan['per_string']} ألواح لكل سلسلة).
    </div>
    """,
    unsafe_allow_html=True,
)
