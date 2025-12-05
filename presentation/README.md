# TruthBot Presentation

This directory contains a Slidev presentation explaining TruthBot's logic, AI methods, and ethical dimensions.

## Quick Start

### Prerequisites

- Node.js >= 18.0
- pnpm (recommended) or npm

### Installation

```bash
cd presentation
pnpm install
# or
npm install
```

### Development

Start the development server:

```bash
pnpm dev
# or
npm run dev
```

The presentation will open in your browser at `http://localhost:3030`

### Export

Export the presentation to PDF:

```bash
pnpm export
# or
npm run export
```

The PDF will be saved in the `dist` directory.

### Build

Build a static version for hosting:

```bash
pnpm build
# or
npm run build
```

## Presentation Content

The presentation covers:

1. **Introduction & Overview**
   - What is TruthBot
   - Key features
   - Mission and capabilities

2. **System Architecture & Logic**
   - Backend and frontend architecture
   - Processing flow
   - Core logic components

3. **AI Methods & Technologies**
   - Text analysis models (BART, RoBERTa, Sentence Transformers)
   - Image analysis models (TrOCR, BLIP)
   - External APIs (Google Fact Check, Vision API)
   - Pattern detection heuristics
   - Model optimization

4. **Ethical Dimensions**
   - Ethical AI principles
   - Privacy & data protection
   - Responsibility & limitations
   - Challenges & mitigations
   - Future considerations

5. **Conclusion**
   - Summary
   - Key takeaways

## Controls

- **Space** or **Arrow Right**: Next slide
- **Arrow Left**: Previous slide
- **F**: Fullscreen
- **O**: Overview mode
- **G**: Go to slide number
- **D**: Drawing mode

## Customization

Edit `slides.md` to modify the presentation content. The file uses:

- Markdown for content
- Frontmatter for configuration
- Vue components for interactivity
- Mermaid diagrams for flowcharts

See [Slidev Documentation](https://sli.dev/guide/) for more details.
