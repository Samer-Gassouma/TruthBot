# TruthBot - AI-Powered Misinformation Detection

TruthBot is an artificial intelligence system designed to detect, analyze, and explain questionable content (text, images, tweets, articles) to help citizens develop digital critical thinking skills.

## 🎯 Features

- **Text Analysis**: Detects misinformation patterns, emotional manipulation, and extracts factual claims
- **Image Analysis**: OCR text extraction, manipulation detection, and image understanding
- **Fact-Checking Integration**: Verifies claims against Google Fact Check Tools API
- **Educational Focus**: Provides explanations to help users understand why content is flagged
- **Ethical AI**: Transparent, explainable, and responsible AI implementation

## 🏗️ Architecture

### Backend (Python/FastAPI)
- **FastAPI**: Modern, fast web framework
- **Transformers (Hugging Face)**: Pre-trained AI models
- **Sentence Transformers**: Text embeddings for similarity matching
- **TrOCR**: Optical Character Recognition for images
- **BLIP**: Image captioning and understanding

### Frontend (Next.js/TypeScript)
- **Next.js 14**: React framework with TypeScript
- **shadcn/ui**: Beautiful, accessible UI components
- **Modern UX**: Clean, intuitive interface with tabs for text/image analysis
- **Real-time Analysis**: Interactive components for content analysis

## 📋 Prerequisites

- Python 3.9+
- Node.js 18+ (for frontend)
- Google Fact Check API key (optional, for fact-checking features)

## 🚀 Quick Start

### Backend Setup

1. **Clone and navigate to project**:
```bash
cd /home/ivan/mindmind
```

2. **Create virtual environment**:
```bash
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**:
```bash
pip install -r requirements.txt
```

4. **Set up environment variables**:
```bash
cp .env.example .env
# Edit .env and add your Google Fact Check API key (optional)
```

   **To set up Google Fact Check API key** (for fact-checking features):
   - See `GOOGLE_API_SETUP.md` for detailed step-by-step instructions
   - Or see `QUICK_API_SETUP.md` for a quick reference
   - You'll need to:
     1. Go to [Google Cloud Console](https://console.cloud.google.com/)
     2. Enable "Fact Check Tools API"
     3. Create an API key
     4. Add it to your `.env` file as `GOOGLE_FACT_CHECK_API_KEY=your_key`

5. **Run the server**:
```bash
python -m backend.main
# Or
uvicorn backend.main:app --reload
```

The API will be available at `http://localhost:8000`

### Frontend Setup

1. **Navigate to frontend directory**:
```bash
cd frontend
```

2. **Install dependencies**:
```bash
npm install
```

3. **Set up environment variables** (optional):
```bash
cp .env.example .env
# Edit .env if your backend is running on a different URL
```

4. **Run the development server**:
```bash
npm run dev
```

The frontend will be available at `http://localhost:3000`

### API Documentation

Once the server is running, visit:
- **Swagger UI**: http://localhost:8000/docs
- **ReDoc**: http://localhost:8000/redoc

## 📡 API Endpoints

### Health Check
```
GET /api/health
```

### Text Analysis
```
POST /api/analyze/text
Body: {
  "text": "Your text here",
  "include_fact_check": false
}
```

### Image Analysis
```
POST /api/analyze/image
Form-data: file (image file)
Query param: include_fact_check (boolean)
```

### Fact-Check
```
POST /api/fact-check?query=Your claim here
```

## 🤖 AI Models Used

### Text Analysis
- **BART-large-mnli**: Claim detection and natural language inference
- **RoBERTa-base-sentiment**: Sentiment and emotional manipulation detection
- **all-MiniLM-L6-v2**: Text embeddings for similarity matching

### Image Analysis
- **TrOCR-base-printed**: Optical Character Recognition
- **BLIP-image-captioning**: Image understanding and captioning
- **Basic manipulation detection**: Pattern analysis

### Fact-Checking
- **Google Fact Check Tools API**: External fact-checking database

## 🧪 Testing

```bash
# Test text analysis
curl -X POST "http://localhost:8000/api/analyze/text" \
  -H "Content-Type: application/json" \
  -d '{"text": "This is a test claim that needs verification.", "include_fact_check": false}'
```

## 📁 Project Structure

```
mindmind/
├── backend/
│   ├── __init__.py
│   ├── main.py              # FastAPI application
│   ├── config.py            # Configuration settings
│   ├── api/
│   │   ├── __init__.py
│   │   └── routes.py        # API endpoints
│   └── models/
│       ├── __init__.py
│       ├── text_analyzer.py # Text analysis module
│       ├── image_analyzer.py # Image analysis module
│       └── fact_checker.py  # Fact-checking module
├── frontend/                # Next.js frontend (coming soon)
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
└── README.md               # This file
```

## 🔒 Ethical Considerations

- **Transparency**: All analysis results include confidence scores and explanations
- **Bias Mitigation**: Models are tested across diverse content types
- **Privacy**: No personal data is stored
- **Responsibility**: System encourages critical thinking, not blind trust
- **Limitations**: Clear disclosure of model limitations and uncertainties

## 📝 Notes

- First run will download AI models (may take several minutes)
- GPU recommended for faster inference but not required
- Google Fact Check API key is optional but recommended for fact-checking features
- Models are loaded on first use (lazy loading)

## 🚧 Development Status

- ✅ Backend API (Python/FastAPI)
- ✅ Text analysis module
- ✅ Image analysis module
- ✅ Fact-checking integration
- ✅ Frontend (Next.js/TypeScript with shadcn/ui)
- ✅ UI Components for text and image analysis
- 🚧 Integration with national challenge platform

## 📧 Submission

For the national challenge, submit as ZIP file containing:
- Source code
- Documentation
- Presentation
- Setup instructions

## 📄 License

This project is developed for the TruthBot challenge.

