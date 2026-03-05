# Gemini SEO CLI

A standalone command-line SEO analysis tool powered by Google's Gemini API and the excellent prompts from the [Claude SEO](https://github.com/AgriciDaniel/claude-seo) project.

This allows you to run expert-level SEO audits directly from your terminal using Gemini models.

## Prerequisites

- Python 3.8+
- A Google Gemini API Key

## Setup & Installation

1. **Clone this repository**:
   ```bash
   git clone https://github.com/yourusername/gemini-seo-cli.git
   cd gemini-seo-cli
   ```

2. **Create a virtual environment (Recommended)**:
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

3. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Set your API Key**:
   Export your Gemini API key as an environment variable:
   ```bash
   export GEMINI_API_KEY="your-api-key"
   ```

## Usage

Run the tool by passing the specific SEO command/skill you want to use, followed by the target URL:

```bash
python gemini_seo.py <command> <url>
```

### Available SEO Commands
* `audit`: Full website SEO audit
* `page`: Single page deep dive
* `technical`: Technical SEO analysis
* `content`: E-E-A-T and content quality check
* `schema`: Structured data validation
* `sitemap`: XML sitemap analysis
* `geo`: AI Search / Generative Engine Optimization
* `programmatic`: Programmatic SEO analysis
* `competitor-pages`: Competitor comparison page analysis

### Examples

Run a full site audit:
```bash
python gemini_seo.py audit https://example.com
```

Analyze a single page for content quality:
```bash
python gemini_seo.py content https://example.com/about
```

## How It Works
The `gemini_seo.py` script reads the highly-tuned markdown prompts located in the `skills/` directory (originally written for Claude), and sends those instructions along with your target URL to the `gemini-2.5-flash` model.

## Credits 
All the SEO prompt engineering and skill definitions (the `.md` files in the `skills` folder) were created by [AgriciDaniel](https://github.com/AgriciDaniel/claude-seo). This repository simply wraps those prompts for use with the Gemini API natively instead of the Claude Code CLI.
