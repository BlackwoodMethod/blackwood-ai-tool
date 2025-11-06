# Blackwood Method AI Backend

Flask-based AI backend service powered by Google Gemini API for the Blackwood Method website.

## Features

- **Brief Analysis**: Analyze client briefs and extract key insights
- **Content Planning**: Generate comprehensive content strategies
- **Email Sequences**: Create automated email campaigns
- **Campaign Strategy**: Build complete marketing campaign plans
- **Competitor Analysis**: Analyze competitor strategies

## API Endpoints

### Health Check
```
GET /
GET /health
```

### AI Services
```
POST /api/analyze-brief
POST /api/generate-content-plan
POST /api/generate-email-sequence
POST /api/generate-campaign-strategy
POST /api/analyze-competitor
```

## Deployment

### Render.com
1. Push to GitHub
2. Connect to Render
3. Set environment variable: `GEMINI_API_KEY`
4. Deploy

### Local Development
```bash
pip install -r requirements.txt
export GEMINI_API_KEY="your-key-here"
python main.py
```

## Environment Variables

- `GEMINI_API_KEY`: Google Gemini API key (required)
- `PORT`: Server port (default: 10000)

## Tech Stack

- Python 3.11
- Flask 3.0
- Google Generative AI (Gemini)
- Flask-CORS
- Gunicorn
