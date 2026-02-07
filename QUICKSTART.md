# ⚡ Quick Start Guide

Get Vertical AI Agent up and running in minutes!

## 🚀 30-Second Setup

### Windows Users
```bash
start.bat
```

### macOS/Linux Users
```bash
chmod +x start.sh
./start.sh
```

That's it! The script will:
- Create a virtual environment
- Install dependencies
- Ask for your OpenAI API key
- Start both services

## 🔑 Get Your OpenAI API Key

1. Go to https://platform.openai.com/api-keys
2. Log in to your OpenAI account (create one if needed)
3. Click "Create new secret key"
4. Copy the key (you won't be able to see it again!)
5. Paste into `.env` file where it says `OPENAI_API_KEY=`

## 📍 Access the Application

Once running, open in your browser:

- **Chat Interface:** http://localhost:8501
- **API Documentation:** http://localhost:8000/docs
- **API Health Check:** http://localhost:8000/health

## 💬 Try These Queries

1. **Check Inventory:**
   > "Do we have any capacitors in stock?"

2. **Get Specifications:**
   > "What's the voltage rating of the HV capacitor?"

3. **Combined Query:**
   > "Check availability and voltage specs for high-voltage capacitors"

4. **Fuzzy Search:**
   > "Show me all resistors"

## 📤 Upload Technical Specs

1. Go to the Streamlit sidebar
2. Click "Upload Tech Specs (PDF)"
3. Select a PDF datasheet
4. Click "📤 Ingest PDF"
5. Now you can ask questions about that PDF!

## 🛠️ Manual Setup (if scripts don't work)

```bash
# Create virtual environment
python -m venv venv

# Activate it
# Windows:
venv\Scripts\activate
# macOS/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Create .env file
cp .env.example .env
# Edit .env and add your OpenAI API key

# Terminal 1: Start backend
python -m uvicorn src.main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2: Start frontend
streamlit run ui/app.py --server.port=8501
```

## 🐳 Using Docker

```bash
docker-compose up --build
```

Then visit http://localhost:8501

## 📋 Sample Inventory

Pre-loaded with:
- CAP-HV-500: High-Voltage Capacitor (150 in stock)
- RES-10K-001: Resistor 10k (5000 in stock)
- CAP-LV-200: Low-Voltage Capacitor (0 in stock)
- IND-100-002: Inductor 100µH (320 in stock)
- CONN-USB-C: USB-C Connector (1200 in stock)

## ❌ Troubleshooting

**"Port 8000/8501 already in use"**
```bash
# Use different ports
python -m uvicorn src.main:app --port 8001
streamlit run ui/app.py --server.port=8502
```

**"OPENAI_API_KEY not found"**
```bash
cp .env.example .env
# Edit .env with your key
```

**"Vector store not found"**
Upload a PDF first using the Streamlit UI

**"Cannot connect to API"**
Make sure backend is running on port 8000

## 📚 Learn More

- See [README.md](README.md) for detailed documentation
- Check [CONTRIBUTING.md](CONTRIBUTING.md) to contribute
- Review [CHANGELOG.md](CHANGELOG.md) for version history
- Read [COMPLETION_SUMMARY.md](COMPLETION_SUMMARY.md) for improvements made

## 🎓 Example PDF to Try

Here's sample content you could paste into a .txt file and convert to PDF:

```
TECHNICAL SPECIFICATION: HIGH-VOLTAGE CAPACITOR TYPE A
Model: CAP-HV-500
Rated Voltage: 500V DC
Capacitance: 10µF
Tolerance: ±5%
Operating Temperature: -20°C to +85°C
ISO Compliance: ISO 2024 Compliant
Dielectric: Polypropylene
Equivalent Series Resistance: <1 ohm
```

## ✅ Next Steps

1. ✅ Setup complete
2. ✅ API key configured
3. ✅ Services running
4. ✅ Upload your first PDF
5. ✅ Ask your first question

---

**Need help?** Check the troubleshooting section in [README.md](README.md)

**Happy querying!** 🚀
