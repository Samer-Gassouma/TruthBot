---
# TruthBot Presentation
theme: seriph
background: https://source.unsplash.com/1920x1080/?technology,ai,security
title: TruthBot - AI-Powered Misinformation Detection
info: |
  ## TruthBot Presentation
  Logic, AI Methods, and Ethical Dimensions
  
  TruthBot Challenge Submission
  
  Team Glitch
class: text-center
drawings:
  persist: false
transition: slide-left
mdc: true
duration: 20min
---

# TruthBot

## AI-Powered Misinformation Detection System

**Detecting, Analyzing, and Explaining Questionable Content**

<div class="pt-8 text-lg text-gray-500 dark:text-gray-400">
  Team Glitch
</div>

<div class="pt-12">
  <span @click="$slidev.nav.next" class="px-2 py-1 rounded cursor-pointer" hover="bg-white bg-opacity-10">
    Press Space for next page
  </span>
</div>

---
layout: default
---

# Agenda

<br>

1. **Introduction & Overview**
2. **System Architecture & Logic**
3. **AI Methods & Technologies**
4. **Ethical Dimensions**
5. **Conclusion & Future Work**

---
layout: section
---

# Introduction & Overview

---
layout: two-cols
layoutClass: gap-4
---

# What is TruthBot?

<v-clicks>

- **AI-powered system** for misinformation detection
- Analyzes **text and images** for questionable content
- Helps citizens develop **digital critical thinking skills**
- Provides **transparent explanations** for flagged content

</v-clicks>

::right::

<div class="flex flex-col gap-4">

<v-clicks>

<div class="border-l-4 border-blue-500 pl-4">
  <div class="text-2xl font-bold">Mission</div>
  <div class="text-sm mt-2">Empower users to critically evaluate digital content</div>
</div>

<div class="border-l-4 border-green-500 pl-4">
  <div class="text-2xl font-bold">Capabilities</div>
  <div class="text-sm mt-2">Text analysis, image verification, fact-checking</div>
</div>

<div class="border-l-4 border-purple-500 pl-4">
  <div class="text-2xl font-bold">Educational</div>
  <div class="text-sm mt-2">Explains why content is flagged</div>
</div>

</v-clicks>

</div>

---
layout: default
---

# Key Features

<div class="grid grid-cols-2 gap-4 mt-8">

<div class="border rounded-lg p-6">
  <div class="text-xl font-bold mb-2">Text Analysis</div>
  <ul class="text-sm space-y-1">
    <li>• Claim extraction</li>
    <li>• Sentiment analysis</li>
    <li>• Pattern detection</li>
    <li>• Emotional manipulation</li>
  </ul>
</div>

<div class="border rounded-lg p-6">
  <div class="text-xl font-bold mb-2">Image Analysis</div>
  <ul class="text-sm space-y-1">
    <li>• OCR text extraction</li>
    <li>• Manipulation detection</li>
    <li>• Deepfake detection</li>
    <li>• Reverse image search</li>
  </ul>
</div>

<div class="border rounded-lg p-6">
  <div class="text-xl font-bold mb-2">Fact-Checking</div>
  <ul class="text-sm space-y-1">
    <li>• Google Fact Check API</li>
    <li>• Verified sources</li>
    <li>• Rating system</li>
    <li>• Source links</li>
  </ul>
</div>

<div class="border rounded-lg p-6">
  <div class="text-xl font-bold mb-2">Educational</div>
  <ul class="text-sm space-y-1">
    <li>• Transparent explanations</li>
    <li>• Confidence scores</li>
    <li>• Risk indicators</li>
    <li>• Learning resources</li>
  </ul>
</div>

</div>

---
layout: section
---

# System Architecture & Logic

---
layout: default
---

# System Architecture

<div class="grid grid-cols-2 gap-8 mt-8">

<div>

## Backend (Python/FastAPI)

<v-clicks>

- **FastAPI** - Modern web framework
- **RESTful API** - `/api/analyze/text`, `/api/analyze/image`
- **Lazy Loading** - Models loaded on first use
- **GPU Support** - Automatic CPU/GPU selection
- **Error Handling** - Graceful fallbacks

</v-clicks>

</div>

<div>

## Frontend (Next.js/TypeScript)

<v-clicks>

- **Next.js 14** - React framework
- **shadcn/ui** - Accessible components
- **Real-time Analysis** - Interactive UI
- **Type Safety** - Full TypeScript
- **Responsive Design** - Mobile-friendly

</v-clicks>

</div>

</div>

---
layout: default
---

# Processing Flow

```mermaid
graph TD
    A[User Input] --> B{Content Type}
    B -->|Text| C[Text Analyzer]
    B -->|Image| D[Image Analyzer]
    
    C --> E[Claim Extraction]
    C --> F[Sentiment Analysis]
    C --> G[Pattern Detection]
    
    D --> H[OCR Extraction]
    D --> I[Image Captioning]
    D --> J[Manipulation Detection]
    D --> K[Deepfake Detection]
    
    E --> L[Fact Checker]
    H --> L
    
    L --> M[Google Fact Check API]
    
    C --> N[Risk Assessment]
    D --> N
    M --> N
    
    N --> O[Results & Explanations]
```

---
layout: default
---

# Core Logic Components

<div class="grid grid-cols-3 gap-4 mt-8">

<div class="border-l-4 border-blue-500 pl-4">
  <div class="text-xl font-bold mb-2">1. Input Validation</div>
  <div class="text-sm">
    • File type checking<br>
    • Size limits<br>
    • Content validation
  </div>
</div>

<div class="border-l-4 border-green-500 pl-4">
  <div class="text-xl font-bold mb-2">2. Multi-Model Analysis</div>
  <div class="text-sm">
    • Parallel processing<br>
    • Model orchestration<br>
    • Result aggregation
  </div>
</div>

<div class="border-l-4 border-purple-500 pl-4">
  <div class="text-xl font-bold mb-2">3. Risk Assessment</div>
  <div class="text-sm">
    • Pattern scoring<br>
    • Confidence levels<br>
    • Overall risk calculation
  </div>
</div>

</div>

<div class="mt-8 border-l-4 border-orange-500 pl-4">
  <div class="text-xl font-bold mb-2">4. Explanation Generation</div>
  <div class="text-sm">
    • Transparent reasoning<br>
    • Educational context<br>
    • Source attribution
  </div>
</div>

---
layout: section
---

# AI Methods & Technologies

---
layout: default
---

# Text Analysis Models

<div class="grid grid-cols-2 gap-6 mt-8">

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">BART-large-mnli</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Purpose:</strong> Claim detection & NLI</div>
    <div>• <strong>Task:</strong> Classify sentences as factual claims, opinions, or questions</div>
    <div>• <strong>Output:</strong> Extracted claims with confidence scores</div>
    <div>• <strong>Model Size:</strong> ~1.6GB</div>
  </div>
</div>

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">RoBERTa-base-sentiment</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Purpose:</strong> Sentiment & emotional manipulation</div>
    <div>• <strong>Task:</strong> Detect sentiment (positive/negative/neutral)</div>
    <div>• <strong>Output:</strong> Sentiment label + manipulation indicators</div>
    <div>• <strong>Training:</strong> Twitter data (latest sentiment model)</div>
  </div>
</div>

</div>

<div class="mt-6 border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">all-MiniLM-L6-v2</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Purpose:</strong> Text embeddings for similarity</div>
    <div>• <strong>Task:</strong> Generate 384-dimensional semantic vectors</div>
    <div>• <strong>Output:</strong> Embeddings for similarity matching</div>
    <div>• <strong>Use Case:</strong> Finding similar content, semantic search</div>
  </div>
</div>

---
layout: default
---

# Image Analysis Models

<div class="grid grid-cols-2 gap-6 mt-8">

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">TrOCR-base-printed</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Purpose:</strong> Optical Character Recognition</div>
    <div>• <strong>Architecture:</strong> Vision Encoder-Decoder</div>
    <div>• <strong>Task:</strong> Extract text from images</div>
    <div>• <strong>Fallback:</strong> Tesseract OCR</div>
    <div>• <strong>Output:</strong> Extracted text with confidence</div>
  </div>
</div>

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">BLIP-image-captioning</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Purpose:</strong> Image understanding</div>
    <div>• <strong>Architecture:</strong> Vision-Language model</div>
    <div>• <strong>Task:</strong> Generate descriptive captions</div>
    <div>• <strong>Output:</strong> Natural language descriptions</div>
    <div>• <strong>Use Case:</strong> Context understanding</div>
  </div>
</div>

</div>

<div class="mt-6 border rounded-lg p-6 bg-yellow-50 dark:bg-yellow-900/20">
  <div class="text-lg font-bold mb-2">⚠️ Note on Deepfake Detection</div>
  <div class="text-sm">
    Current implementation uses basic heuristics. For production, specialized models like
    <strong>FaceForensics++</strong> or <strong>DeepFake Detection</strong> models are recommended.
    Reverse image search helps find original sources.
  </div>
</div>

---
layout: default
---

# External APIs & Services

<div class="grid grid-cols-2 gap-6 mt-8">

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">Google Fact Check Tools API</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Purpose:</strong> Verify claims against fact-check database</div>
    <div>• <strong>Sources:</strong> Verified fact-checking organizations</div>
    <div>• <strong>Output:</strong> Ratings (True/False/Mostly False, etc.)</div>
    <div>• <strong>Rate Limits:</strong> Managed via request limiting</div>
  </div>
</div>

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">Google Vision API</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Purpose:</strong> Reverse image search</div>
    <div>• <strong>Features:</strong> Web detection, similar images</div>
    <div>• <strong>Output:</strong> Original sources, matching pages</div>
    <div>• <strong>Use Case:</strong> Find original images, detect reposts</div>
  </div>
</div>

</div>

---
layout: default
---

# Pattern Detection Heuristics

<div class="grid grid-cols-2 gap-4 mt-8">

<div class="border-l-4 border-red-500 pl-4">
  <div class="font-bold mb-2">Text Patterns</div>
  <ul class="text-sm space-y-1">
    <li>• Excessive capitalization (>30%)</li>
    <li>• Multiple exclamation marks (>3)</li>
    <li>• Urgency language</li>
    <li>• Conspiracy terminology</li>
    <li>• Lack of sources</li>
    <li>• Vague claims</li>
  </ul>
</div>

<div class="border-l-4 border-blue-500 pl-4">
  <div class="font-bold mb-2">Image Patterns</div>
  <ul class="text-sm space-y-1">
    <li>• High contrast anomalies</li>
    <li>• Unnatural color distribution</li>
    <li>• Low resolution/quality</li>
    <li>• Compression artifacts</li>
    <li>• Metadata inconsistencies</li>
  </ul>
</div>

</div>

<div class="mt-6 p-4 bg-blue-50 dark:bg-blue-900/20 rounded-lg">
  <div class="text-sm">
    <strong>Risk Scoring:</strong> Each pattern contributes to an overall risk score.
    High risk (4+ patterns), Medium (2-3), Low (0-1).
  </div>
</div>

---
layout: default
---

# Model Selection & Optimization

<div class="space-y-4 mt-8">

<div class="border rounded-lg p-4">
  <div class="font-bold mb-2">GPU/CPU Selection</div>
  <div class="text-sm">
    • Automatic detection of GPU availability<br>
    • Memory checks (requires 2GB+ free for image models)<br>
    • Graceful fallback to CPU if insufficient memory<br>
    • CUDA memory management with cache clearing
  </div>
</div>

<div class="border rounded-lg p-4">
  <div class="font-bold mb-2">Performance Optimizations</div>
  <div class="text-sm">
    • Lazy loading - models loaded on first use<br>
    • Batch processing where possible<br>
    • Request limiting for API calls<br>
    • Result caching (future enhancement)
  </div>
</div>

<div class="border rounded-lg p-4">
  <div class="font-bold mb-2">Resource Management</div>
  <div class="text-sm">
    • GPU cache clearing after each analysis<br>
    • Memory monitoring and warnings<br>
    • Timeout handling for API requests<br>
    • Error recovery mechanisms
  </div>
</div>

</div>

---
layout: section
---

# Ethical Dimensions

---
layout: default
---

# Ethical AI Principles

<div class="grid grid-cols-2 gap-6 mt-8">

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">Transparency</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Explainable AI:</strong> All results include reasoning</div>
    <div>• <strong>Confidence Scores:</strong> Users see model confidence</div>
    <div>• <strong>Source Attribution:</strong> Fact-checks link to sources</div>
    <div>• <strong>Model Disclosure:</strong> Clear about which models are used</div>
  </div>
</div>

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">Fairness & Bias</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Diverse Training:</strong> Models trained on diverse datasets</div>
    <div>• <strong>Bias Testing:</strong> Tested across content types</div>
    <div>• <strong>Cultural Sensitivity:</strong> Language-aware processing</div>
    <div>• <strong>No Discrimination:</strong> Content-agnostic analysis</div>
  </div>
</div>

</div>

---
layout: default
---

# Privacy & Data Protection

<div class="grid grid-cols-2 gap-6 mt-8">

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">Privacy First</div>
  <div class="text-sm space-y-2">
    <div>• <strong>No Data Storage:</strong> Content not persisted</div>
    <div>• <strong>Ephemeral Processing:</strong> Analysis only, no retention</div>
    <div>• <strong>Local Processing:</strong> Models run locally when possible</div>
    <div>• <strong>API Security:</strong> Secure transmission (HTTPS)</div>
  </div>
</div>

<div class="border rounded-lg p-6">
  <div class="text-2xl font-bold mb-3">User Control</div>
  <div class="text-sm space-y-2">
    <div>• <strong>Opt-in Features:</strong> Fact-checking is optional</div>
    <div>• <strong>User Choice:</strong> Users decide what to analyze</div>
    <div>• <strong>No Tracking:</strong> No user behavior tracking</div>
    <div>• <strong>Data Minimization:</strong> Only necessary data processed</div>
  </div>
</div>

</div>

---
layout: default
---

# Responsibility & Limitations

<div class="space-y-4 mt-8">

<div class="border-l-4 border-orange-500 pl-4">
  <div class="text-xl font-bold mb-2">Educational Focus</div>
  <div class="text-sm">
    TruthBot is designed to <strong>promote critical thinking</strong>, not replace it.
    Results are indicators, not definitive judgments. Users are encouraged to
    verify information from multiple reliable sources.
  </div>
</div>

<div class="border-l-4 border-red-500 pl-4">
  <div class="text-xl font-bold mb-2">⚠️ Acknowledged Limitations</div>
  <div class="text-sm space-y-1">
    • Models may have false positives/negatives<br>
    • Deepfake detection is basic (needs specialized models)<br>
    • Fact-check database coverage may be incomplete<br>
    • Language limitations (primarily English)<br>
    • Context-dependent accuracy varies
  </div>
</div>

<div class="border-l-4 border-blue-500 pl-4">
  <div class="text-xl font-bold mb-2">Best Practices</div>
  <div class="text-sm space-y-1">
    • Always verify from multiple sources<br>
    • Consider context and source credibility<br>
    • Be aware of model limitations<br>
    • Use as a tool, not the sole authority
  </div>
</div>

</div>

---
layout: default
---

# Ethical Challenges & Mitigations

<div class="grid grid-cols-2 gap-6 mt-8">

<div class="border rounded-lg p-6">
  <div class="font-bold mb-3 text-red-600">Challenges</div>
  <ul class="text-sm space-y-2">
    <li>• <strong>Censorship Concerns:</strong> Risk of over-flagging legitimate content</li>
    <li>• <strong>Bias in Models:</strong> Training data may contain biases</li>
    <li>• <strong>False Positives:</strong> Legitimate content flagged incorrectly</li>
    <li>• <strong>Adversarial Attacks:</strong> Content designed to evade detection</li>
  </ul>
</div>

<div class="border rounded-lg p-6">
  <div class="font-bold mb-3 text-green-600">Mitigations</div>
  <ul class="text-sm space-y-2">
    <li>• <strong>Transparency:</strong> Show reasoning, not just results</li>
    <li>• <strong>Conservative Thresholds:</strong> Prefer false negatives over false positives</li>
    <li>• <strong>Human Review:</strong> Encourage user verification</li>
    <li>• <strong>Continuous Improvement:</strong> Regular model updates and testing</li>
  </ul>
</div>

</div>

<div class="mt-6 p-4 bg-green-50 dark:bg-green-900/20 rounded-lg">
  <div class="text-sm">
    <strong>Core Principle:</strong> TruthBot empowers users to make informed decisions
    rather than making decisions for them. It's a tool for education and awareness.
  </div>
</div>

---
layout: default
---

# Future Ethical Considerations

<div class="space-y-4 mt-8">

<div class="border rounded-lg p-4">
  <div class="font-bold mb-2">Research & Development</div>
  <div class="text-sm">
    • Ongoing bias testing and mitigation<br>
    • Diverse dataset collection and curation<br>
    • Model interpretability research<br>
    • User feedback integration
  </div>
</div>

<div class="border rounded-lg p-4">
  <div class="font-bold mb-2">Global Accessibility</div>
  <div class="text-sm">
    • Multi-language support expansion<br>
    • Cultural context awareness<br>
    • Regional fact-check database integration<br>
    • Low-resource language support
  </div>
</div>

<div class="border rounded-lg p-4">
  <div class="font-bold mb-2">Community Engagement</div>
  <div class="text-sm">
    • Open-source development<br>
    • Community feedback mechanisms<br>
    • Transparent development process<br>
    • Collaborative improvement
  </div>
</div>

</div>

---
layout: section
---

# Conclusion

---
layout: default
---

# Summary

<div class="grid grid-cols-3 gap-4 mt-8">

<div class="border rounded-lg p-4 text-center">
  <div class="font-bold mb-2">Architecture</div>
  <div class="text-sm">FastAPI backend + Next.js frontend with modular AI components</div>
</div>

<div class="border rounded-lg p-4 text-center">
  <div class="font-bold mb-2">AI Methods</div>
  <div class="text-sm">BART, RoBERTa, TrOCR, BLIP + pattern detection heuristics</div>
</div>

<div class="border rounded-lg p-4 text-center">
  <div class="font-bold mb-2">Ethics</div>
  <div class="text-sm">Transparency, privacy, fairness, and educational focus</div>
</div>

</div>

<div class="mt-8 p-6 bg-gradient-to-r from-blue-500 to-purple-500 text-white rounded-lg">
  <div class="text-xl font-bold mb-2">TruthBot: Empowering Digital Critical Thinking</div>
  <div class="text-sm">
    A transparent, explainable AI system designed to help users develop
    critical thinking skills in the digital age.
  </div>
</div>

---
layout: default
---

# Team Glitch

<div class="text-center mt-12">

<div class="text-4xl font-bold mb-6">Team Glitch</div>

<div class="text-xl mb-8 text-gray-600 dark:text-gray-400">
  TruthBot - AI-Powered Misinformation Detection
</div>

<div class="text-lg space-y-2">
  <div>Building transparent AI systems for digital literacy</div>
  <div class="text-sm text-gray-500 mt-4">
    Empowering critical thinking through technology
  </div>
</div>

</div>

---
layout: default
---

# Thank You

<div class="text-center mt-20">

<div class="text-2xl font-bold mb-4">Questions & Discussion</div>

<div class="text-lg text-gray-600 dark:text-gray-400 mb-2">
  TruthBot - AI-Powered Misinformation Detection
</div>

<div class="text-md text-gray-500 mb-6">
  Team Glitch
</div>

<div class="mt-8 text-sm text-gray-500">
  Built with transparency, responsibility, and educational purpose
</div>

</div>
