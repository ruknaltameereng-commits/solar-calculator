<!DOCTYPE html>
<html lang="ar" dir="rtl">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>حاسبة المنظومات الشمسية - النظام النهائي</title>
  <style>
    :root {
      --bg: #f4f7fb;
      --card: #ffffff;
      --primary: #0f4c81;
      --primary-dark: #093256;
      --accent: #0ea5e9;
      --success: #15803d;
      --text: #1e293b;
      --muted: #64748b;
      --border: #e2e8f0;
    }

    * {
      box-sizing: border-box;
      font-family: "Segoe UI", Tahoma, Geneva, Verdana, sans-serif;
    }

    body {
      margin: 0;
      padding: 20px;
      background: var(--bg);
      color: var(--text);
      line-height: 1.6;
    }

    .container {
      max-width: 980px;
      margin: 0 auto;
    }

    .header {
      background: linear-gradient(135deg, var(--primary), var(--primary-dark));
      color: #fff;
      padding: 24px;
      border-radius: 14px;
      margin-bottom: 20px;
      box-shadow: 0 8px 24px rgba(15, 76, 129, 0.18);
    }

    .header h1 {
      margin: 0 0 6px;
      font-size: 1.5rem;
    }

    .header p {
      margin: 0;
      opacity: 0.9;
      font-size: 0.95rem;
    }

    .card {
      background: var(--card);
      border: 1px solid var(--border);
      border-radius: 14px;
      padding: 22px;
      margin-bottom: 20px;
      box-shadow: 0 2px 10px rgba(0, 0, 0, 0.03);
    }

    .card h2 {
      margin: 0 0 16px;
      font-size: 1.15rem;
      color: var(--primary);
      border-bottom: 2px solid var(--border);
      padding-bottom: 10px;
    }

    .grid {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
      gap: 14px;
    }

    .field label {
      display: block;
      font-weight: 600;
      margin-bottom: 6px;
      font-size: 0.9rem;
    }

    .field input,
    .field select {
      width: 100%;
      padding: 10px 12px;
      border: 1px solid #cbd5e1;
      border-radius: 8px;
      font-size: 0.95rem;
      background: #fff;
    }

    .checkbox-row {
      display: flex;
      flex-wrap: wrap;
      gap: 18px;
      margin-top: 16px;
      padding-top: 14px;
      border-top: 1px dashed var(--border);
    }

    .checkbox-row label {
      display: flex;
      align-items: center;
      gap: 8px;
      cursor: pointer;
      font-weight: 600;
      font-size: 0.92rem;
    }

    .btn-calc {
      margin-top: 18px;
      background: var(--primary);
      color: #fff;
      border: none;
      padding: 12px 26px;
      border-radius: 9px;
      font-size: 1rem;
      font-weight: 700;
      cursor: pointer;
      transition: 0.2s ease;
    }

    .btn-calc:hover {
      background: var(--primary-dark);
    }

    .stats {
      display: grid;
      grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
      gap: 12px;
      margin-bottom: 18px;
    }

    .stat-box {
      background: #f8fafc;
      border: 1px solid var(--border);
      border-radius: 10px;
      padding: 14px;
    }

    .stat-box .title {
      font-size: 0.82rem;
      color: var(--muted);
    }

    .stat-box .val {
      font-size: 1.2rem;
      font-weight: 700;
      color: var(--primary);
      margin-top: 4px;
    }

    table {
      width: 100%;
      border-collapse: collapse;
      margin-top: 10px;
    }

    th, td {
      padding: 11px 12px;
      border-bottom: 1px solid var(--border);
      text-align: right;
      font-size: 0.93rem;
    }

    th {
      background: #f1f5f9;
      color: var(--primary);
      font-weight: 700;
    }

    .total-row td {
      background: #ecfdf5;
      color: var(--success);
      font-weight: 800;
      font-size: 1.05rem;
      border-top: 2px solid #86efac;
    }

    .note {
      margin-top: 14px;
      padding: 12px 14px;
      background: #f0f9ff;
      border-right: 4px solid var(--accent);
      border-radius: 8px;
      font-size: 0.9rem;
      color: #0c4a6e;
    }
  </style>
</head>
<body>
  <div class="container">
    <div class="header">
      <h1>حاسبة المنظومات الشمسية المتكاملة</h1>
      <p>لوح 640W ($175) • حد أقصى 9 ألواح للسلسلة مع مساواة الألواح • ملحقات DC ($30/سلسلة) • بورد AC ($24) • تأريض ($160)</p>
    </div>

    <div class="card">
      <h2>1. معطيات طلب الزبون</h2>
      <div class="grid">
        <div class="field">
          <label for="dayAmps">الحمل النهاري (أمبير)</label>
          <input type="number" id="dayAmps" value="25" min="1" step="1" />
        </div>
        <div class="field">
          <label for="nightAmps">الحمل الليلي (أمبير)</label>
          <input type="number" id="nightAmps" value="15" min="0" step="1" />
        </div>
        <div class="field">
          <label for="nightHours">ساعات التشغيل الليلي</label>
          <input type="number" id="nightHours" value="4" min="0" step="0.5" />
        </div>
        <div class="field">
          <label for="chargeMode">طريقة الشحن</label>
          <select id="chargeMode">
            <option value="hybrid" selected>ألواح + شبكة وطنية</option>
            <option value="solar">ألواح فقط</option>
          </select>
        </div>
      </div>

      <div class="checkbox-row">
        <label>
          <input type="checkbox" id="economyMode" />
          منظومة اقتصادية (Growatt عند التوفر)
        </label>
        <label>
          <input type="checkbox" id="hvMode" />
          نظام جهد عالي (High Voltage)
        </label>
      </div>

      <button class="btn-calc" onclick="calculateSystem()">احسب المنظومة الآن</button>
    </div>

    <div class="card" id="resultCard">
      <h2>2. نتائج التحليل الفني وكشف التكلفة (بدون أجور النصب)</h2>
      <div class="stats" id="statsGrid"></div>

      <table>
        <thead>
          <tr>
            <th>الفقرة</th>
            <th>المواصفات والتفاصيل</th>
            <th>التكلفة ($)</th>
          </tr>
        </thead>
        <tbody id="costBody"></tbody>
      </table>

      <div class="note" id="technicalNote"></div>
    </div>
  </div>

  <script>
    const CONSTANTS = {
      voltage: 230,
      batteryFactor: 0.285,
      sunHours: 9,
      lossFactor: 0.9,
      panelWatts: 640,
      panelPrice: 175,
      maxPanelsPerString: 9,
      dcAccessoryPerString: 30, // قاطع 5$ + 2 MC4 (2$) + فيوز 3$ + أنابيب 20m (20$)
      dcWireMetersPerString: 40,
      acBoardPrice: 24,       // قاطع 60A (6$) + 2 حماية ذكية (18$)
      earthingPrice: 160      // وتد 20$ + سلك 30m (100$) + مادة 20$ + أجور 20$
    };

    // تقسيم الألواح بالتساوي مع حد أقصى 9 ألواح للسلسلة (أو حتى 16 في وضع HV عند الحاجة)
    function distributePanelsEqual(targetPanels, isHV) {
      if (targetPanels <= 0) return { panels: 0, strings: 0, perString: 0 };

      if (isHV && targetPanels >= 32) {
        // توزيع متساوٍ بجهد عالي مع مراعاة عدم تجاوز 16 لوح للسلسلة
        let strings = Math.ceil(targetPanels / 16);
        while (targetPanels % strings !== 0) {
          targetPanels++;
          strings = Math.ceil(targetPanels / 16);
        }
        return {
          panels: targetPanels,
          strings,
          perString: targetPanels / strings
        };
      }

      // القاعدة القياسية: حد أقصى 9 ألواح للسلسلة + مساواة عدد الألواح في جميع السلاسل
      let panels = targetPanels;
      let strings = Math.ceil(panels / CONSTANTS.maxPanelsPerString);
      while (panels % strings !== 0) {
        panels++;
        strings = Math.ceil(panels / CONSTANTS.maxPanelsPerString);
      }

      return {
        panels,
        strings,
        perString: panels / strings
      };
    }

    function selectInverter(peakKwWithMargin, isEconomy, isHV) {
      if (isHV) {
        if (peakKwWithMargin <= 32) {
          return { name: "Deye HV 30kW Three-Phase Hybrid", price: 3800 };
        }
        return { name: "Deye HV 50kW Three-Phase Hybrid", price: 5200 };
      }

      if (peakKwWithMargin <= 6.5) {
        if (isEconomy) {
          return { name: "Growatt Hybrid 6kW (اقتصادي)", price: 950 };
        }
        return { name: "Deye / Solis Hybrid 6kW", price: 1350 };
      }

      if (peakKwWithMargin <= 8.5) {
        return { name: "Deye / Solis Hybrid 8kW", price: 1550 };
      }

      if (peakKwWithMargin <= 11.5) {
        if (isEconomy) {
          return { name: "Growatt Hybrid 10kW (اقتصادي)", price: 1100 };
        }
        return { name: "Deye Hybrid 10kW", price: 1750 };
      }

      if (peakKwWithMargin <= 14.5) {
        return { name: "Deye Hybrid 12kW Single Phase", price: 1900 };
      }

      const numUnits = Math.ceil(peakKwWithMargin / 10);
      const unitPrice = 1750;
      return {
        name: `ربط ${numUnits} عواكس Deye 10kW بالتوازي (${numUnits * 10}kW)`,
        price: numUnits * unitPrice
      };
    }

    function selectBatteryBank(requiredKwh, isHV) {
      if (requiredKwh <= 0) {
        return { name: "بدون بطاريات", totalKwh: 0, price: 0 };
      }

      if (isHV) {
        if (requiredKwh <= 116) {
          return { name: "AOKLY HV Battery Rack (115 kWh + BMS)", totalKwh: 115, price: 14100 };
        }
        return { name: "Deye / BICODI HV Battery Cabinet (120 kWh + BMS)", totalKwh: 120, price: 15200 };
      }

      // خيارات بطاريات الليثيوم القياسية (48V)
      if (requiredKwh <= 10.5) {
        return { name: "1 بطارية AOKLY سعة 10.24 kWh", totalKwh: 10.24, price: 1390 };
      }
      if (requiredKwh <= 12.5) {
        return { name: "1 بطارية BICODI سعة 12 kWh", totalKwh: 12, price: 1400 };
      }
      if (requiredKwh <= 18) {
        return { name: "1 بطارية BICODI سعة 17.66 kWh", totalKwh: 17.66, price: 2100 };
      }
      if (requiredKwh <= 24.5) {
        return { name: "2 بطارية BICODI سعة 12 kWh (الإجمالي 24 kWh)", totalKwh: 24, price: 2800 };
      }
      if (requiredKwh <= 36) {
        return { name: "2 بطارية BICODI سعة 17.66 kWh (الإجمالي 35.32 kWh)", totalKwh: 35.32, price: 4200 };
      }
      if (requiredKwh <= 46) {
        return { name: "3 بطاريات AOKLY سعة 15 kWh (الإجمالي 45 kWh)", totalKwh: 45, price: 5100 };
      }
      if (requiredKwh <= 54) {
        return { name: "3 بطاريات BICODI سعة 17.66 kWh (الإجمالي 52.98 kWh)", totalKwh: 52.98, price: 6300 };
      }

      const count = Math.ceil(requiredKwh / 17.66);
      return {
        name: `${count} بطاريات BICODI سعة 17.66 kWh`,
        totalKwh: +(count * 17.66).toFixed(2),
        price: count * 2100
      };
    }

    function calculateSystem() {
      const dayAmps = parseFloat(document.getElementById("dayAmps").value) || 0;
      const nightAmps = parseFloat(document.getElementById("nightAmps").value) || 0;
      const nightHours = parseFloat(document.getElementById("nightHours").value) || 0;
      const isEconomy = document.getElementById("economyMode").checked;
      const isHV = document.getElementById("hvMode").checked;

      // 1. سعة البطاريات
      const batteryKwh = +(nightAmps * CONSTANTS.batteryFactor * nightHours).toFixed(2);
      const battery = selectBatteryBank(batteryKwh, isHV);

      // 2. قدرة العاكس
      const dayKw = +((dayAmps * CONSTANTS.voltage) / 1000).toFixed(2);
      const inverterMarginKw = +(dayKw * 1.2).toFixed(2);
      const inverter = selectInverter(inverterMarginKw, isEconomy, isHV);

      // 3. مصفوفة الألواح وتوزيع السلاسل
      const chargingKw = batteryKwh / CONSTANTS.sunHours;
      const continuousKw = dayKw + chargingKw;
      const requiredKwp = continuousKw / CONSTANTS.lossFactor;
      const rawPanels = Math.ceil((requiredKwp * 1000) / CONSTANTS.panelWatts);
      const arrayPlan = distributePanelsEqual(rawPanels, isHV);
      const actualKwp = +((arrayPlan.panels * CONSTANTS.panelWatts) / 1000).toFixed(2);

      // 4. التكاليف
      const panelsCost = arrayPlan.panels * CONSTANTS.panelPrice;
      const dcCost = arrayPlan.strings * CONSTANTS.dcAccessoryPerString;
      const totalDcMeters = arrayPlan.strings * CONSTANTS.dcWireMetersPerString;
      const totalCost =
        inverter.price +
        battery.price +
        panelsCost +
        dcCost +
        CONSTANTS.acBoardPrice +
        CONSTANTS.earthingPrice;

      // عرض الإحصائيات
      document.getElementById("statsGrid").innerHTML = `
        <div class="stat-box">
          <div class="title">الطاقة الليلية المطلوبة</div>
          <div class="val">${batteryKwh} kWh</div>
        </div>
        <div class="stat-box">
          <div class="title">الحمل النهاري (مع 20% أمان)</div>
          <div class="val">${dayKw} kW (${inverterMarginKw} kW)</div>
        </div>
        <div class="stat-box">
          <div class="title">عدد الألواح (640W)</div>
          <div class="val">${arrayPlan.panels} لوح (${actualKwp} kWp)</div>
        </div>
        <div class="stat-box">
          <div class="title">توزيع السلاسل</div>
          <div class="val">${arrayPlan.strings} × ${arrayPlan.perString} ألواح</div>
        </div>
      `;

      // عرض جدول الكلفة
      document.getElementById("costBody").innerHTML = `
        <tr>
          <td><strong>العاكس (Inverter)</strong></td>
          <td>${inverter.name}</td>
          <td><strong>$${inverter.price.toLocaleString()}</strong></td>
        </tr>
        <tr>
          <td><strong>بنك البطاريات</strong></td>
          <td>${battery.name}</td>
          <td><strong>$${battery.price.toLocaleString()}</strong></td>
        </tr>
        <tr>
          <td><strong>الألواح والهياكل</strong></td>
          <td>${arrayPlan.panels} لوح 640W ($${CONSTANTS.panelPrice} × ${arrayPlan.panels}) — موزعة ${arrayPlan.strings} سلاسل × ${arrayPlan.perString} ألواح</td>
          <td><strong>$${panelsCost.toLocaleString()}</strong></td>
        </tr>
        <tr>
          <td><strong>ملحقات الـ DC والقواطع</strong></td>
          <td>${arrayPlan.strings} سلاسل × $${CONSTANTS.dcAccessoryPerString} (يشمل ${totalDcMeters}m أسلاك DC + قواطع + MC4 + فيوز + أنابيب)</td>
          <td><strong>$${dcCost.toLocaleString()}</strong></td>
        </tr>
        <tr>
          <td><strong>بورد الـ AC والتوزيع</strong></td>
          <td>قاطع 60A ($6) + 2 جوزة حماية ذكية ($18)</td>
          <td><strong>$${CONSTANTS.acBoardPrice}</strong></td>
        </tr>
        <tr>
          <td><strong>منظومة التأريض الشاملة</strong></td>
          <td>وتد نحاسي ($20) + سلك 30m ($100) + مادة تأريض ($20) + أجور ($20)</td>
          <td><strong>$${CONSTANTS.earthingPrice}</strong></td>
        </tr>
        <tr class="total-row">
          <td colspan="2">الإجمالي النهائي (عدا أجور النصب)</td>
          <td>$${totalCost.toLocaleString()}</td>
        </tr>
      `;

      document.getElementById("technicalNote").textContent =
        `تم الحساب وفق 9 ساعات إشعاع شمسي ومعامل فقد 10% مع ضمان مساواة عدد الألواح في جميع السلاسل (${arrayPlan.perString} ألواح لكل سلسلة).`;
    }

    // تشغيل الحساب تلقائياً عند فتح الصفحة
    calculateSystem();
  </script>
</body>
</html>
