# Streamlit Setup Guide (Tamil & English)
# Streamlit அமைப்பு வழிகாட்டி

---

## 🚀 விரைவான தொடக்கம் / Quick Start

### மிக எளிதான முறை! / Easiest Method!

---

## படி 1: Python நிறுவுதல் / Step 1: Install Python

**Tamil:**
- Python.org-ல் சென்று Python-ஐ download செய்யவும்
- Python 3.8 அல்லது அதற்கு மேல் தேவை
- https://python.org/downloads

**English:**
- Download Python from python.org
- Python 3.8+ required
- https://python.org/downloads

---

## படி 2: கோப்புறையை உருவாக்குதல் / Step 2: Create Folder

**Windows PowerShell:**
```powershell
mkdir payment-analyzer
cd payment-analyzer
```

**Tamil:**
- ஒரு புதிய கோப்புறை உருவாக்கவும்
- அந்த கோப்புறைக்குள் செல்லவும்

---

## படி 3: கோப்புகளை நகலெடுக்கவும் / Step 3: Copy Files

**Tamil:**
இந்த இரண்டு கோப்புகளையும் உங்கள் payment-analyzer கோப்புறையில் வைக்கவும்:
1. `streamlit_payment_analyzer.py`
2. `requirements_streamlit.txt`

**English:**
Place these two files in your payment-analyzer folder:
1. `streamlit_payment_analyzer.py`
2. `requirements_streamlit.txt`

---

## படி 4: தேவையான பேக்கேஜ்களை நிறுவுதல் / Step 4: Install Packages

**PowerShell-ல் இதை type செய்யவும்:**
```powershell
pip install streamlit pandas numpy
```

**அல்லது / Or:**
```powershell
pip install -r requirements_streamlit.txt
```

**Tamil:**
- இது சிறிது நேரம் எடுக்கும் (2-3 நிமிடங்கள்)
- Internet இணைப்பு தேவை

---

## படி 5: இயக்குதல் / Step 5: Run

**இந்த கட்டளையை type செய்யவும் / Type this command:**
```powershell
streamlit run streamlit_payment_analyzer.py
```

**Tamil:**
- உங்கள் browser-ல் தானாக திறக்கும்!
- URL: http://localhost:8501

---

## 🎯 பயன்படுத்துதல் / How to Use

**Tamil வழிமுறைகள் / Tamil Instructions:**

1. **"▶️ Start Monitoring" பட்டனை கிளிக் செய்யவும்**
   - Transactions தானாக வர ஆரம்பிக்கும்

2. **Dashboard-ஐ பார்க்கவும்**
   - மொத்த Transactions
   - Blocked எண்ணிக்கை
   - Approved எண்ணிக்கை
   - Risk scores

3. **நிறுத்த "⏸️ Stop Monitoring" கிளிக் செய்யவும்**

---

## 📊 திரையில் என்ன காண்பீர்கள் / What You'll See

**Tamil:**
1. **Statistics** - மேலே 5 cards
   - Total transactions
   - Blocked count
   - Under review
   - Approved count
   - Total amount

2. **Live Table** - நடுவில் பெரிய table
   - ஒவ்வொரு transaction-ம் 
   - Risk score காட்டும்
   - Color coded (Red/Yellow/Green)

3. **Charts** - கீழே graphs
   - Risk distribution
   - Threat levels

---

## 💡 Tips / குறிப்புகள்

**Tamil:**
- ⚠️ **Red** = High risk = தடுக்கப்பட்டது
- 🟡 **Yellow** = Medium risk = Review தேவை
- ✅ **Green** = Low risk = Approved

**Sidebar-ல்:**
- Model weights பார்க்கலாம்
- Thresholds பார்க்கலாம்

---

## 🔧 சிக்கல் தீர்வுகள் / Troubleshooting

### Problem 1: "pip is not recognized"

**Solution:**
```powershell
python -m pip install streamlit pandas numpy
```

### Problem 2: Port already in use

**Tamil:** வேறு port-ல் run செய்ய:
```powershell
streamlit run streamlit_payment_analyzer.py --server.port 8502
```

### Problem 3: Browser தானாக open ஆகவில்லை

**Tamil:** 
- Manually-ஆக இந்த URL-ஐ browser-ல் திறக்கவும்:
- http://localhost:8501

### Problem 4: Module not found error

**Solution:**
```powershell
pip install --upgrade streamlit pandas numpy
```

---

## 🎨 Customization / தனிப்பயனாக்கம்

**Tamil:**
Code-ஐ edit செய்ய:
1. Notepad++ அல்லது VS Code-ல் திறக்கவும்
2. `streamlit_payment_analyzer.py` கோப்பை edit செய்யவும்
3. Save செய்து browser-ஐ refresh செய்யவும்

**Change colors, thresholds, weights எல்லாம் முடியும்!**

---

## 📱 மொபைல்-ல் பார்க்க / View on Mobile

**Tamil:**
1. உங்கள் கணினியின் IP address கண்டுபிடிக்கவும்
2. Mobile browser-ல் type செய்யவும்: `http://YOUR_IP:8501`
3. Same WiFi-ல் இருக்க வேண்டும்

---

## ⚡ மிக விரைவான முறை / Ultra Quick Method

**Tamil:**
```powershell
# ஒரே கட்டளையில் எல்லாம்!
pip install streamlit pandas numpy && streamlit run streamlit_payment_analyzer.py
```

---

## ✅ வெற்றி! / Success!

**Tamil:**
Browser-ல் திறந்தால் வெற்றி!
- Dashboard காணலாம்
- Start Monitoring கிளிக் செய்யலாம்
- Real-time transactions பார்க்கலாம்

---

## 📞 உதவி தேவையா? / Need Help?

**சிக்கல் இருந்தால் / If you have issues:**
1. Error message முழுவதும் படிக்கவும்
2. Python version சரியா பார்க்கவும்: `python --version`
3. Packages installed-ஆ பார்க்கவும்: `pip list`

---

## 🎓 Learn More / மேலும் கற்க

**Tamil:**
- Streamlit documentation: https://docs.streamlit.io
- Python tutorials: https://python.org/doc
- ML basics: YouTube-ல் தேடவும்

---

**வாழ்த்துக்கள்! நீங்கள் செய்துவிட்டீர்கள்! 🎉**

**Congratulations! You did it! 🎉**
