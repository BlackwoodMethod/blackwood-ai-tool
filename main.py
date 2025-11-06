from flask import Flask, request, jsonify
from flask_cors import CORS
import google.generativeai as genai
import os
import json

app = Flask(__name__)
CORS(app)

# Configure Gemini API
GEMINI_API_KEY = os.environ.get('GEMINI_API_KEY')
genai.configure(api_key=GEMINI_API_KEY)
model = genai.GenerativeModel('gemini-pro')

@app.route('/')
def home():
    return jsonify({
        'status': 'online',
        'service': 'Blackwood Method AI Backend',
        'version': '1.0.0'
    })

@app.route('/health')
def health():
    return jsonify({'status': 'healthy'})

@app.route('/api/analyze-brief', methods=['POST'])
def analyze_brief():
    """Analyze a client brief and generate AI insights"""
    try:
        data = request.json
        brief_text = data.get('brief', '')
        
        if not brief_text:
            return jsonify({'error': 'No brief provided'}), 400
        
        prompt = f"""You are an AI assistant for a digital marketing agency. Analyze this client brief and provide:

1. Key Objectives (3-5 bullet points)
2. Target Audience Analysis
3. Recommended Content Strategy
4. Suggested Campaign Timeline
5. Key Performance Indicators (KPIs)

Client Brief:
{brief_text}

Provide a structured, professional response that an agency can use immediately."""
        
        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'analysis': response.text,
            'brief_length': len(brief_text)
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-content-plan', methods=['POST'])
def generate_content_plan():
    """Generate a content plan based on objectives"""
    try:
        data = request.json
        objectives = data.get('objectives', '')
        audience = data.get('audience', '')
        duration = data.get('duration', '30 days')
        
        prompt = f"""Create a detailed content marketing plan for a digital marketing agency client:

Objectives: {objectives}
Target Audience: {audience}
Duration: {duration}

Provide:
1. Content Themes (5-7 themes)
2. Content Calendar (specific post ideas with dates)
3. Content Formats (blog, video, social, email)
4. Distribution Channels
5. Engagement Tactics

Format as a professional content strategy document."""
        
        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'content_plan': response.text
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-email-sequence', methods=['POST'])
def generate_email_sequence():
    """Generate an email automation sequence"""
    try:
        data = request.json
        campaign_type = data.get('campaign_type', 'welcome')
        audience = data.get('audience', '')
        goal = data.get('goal', '')
        
        prompt = f"""Create a 5-email automation sequence for a digital marketing campaign:

Campaign Type: {campaign_type}
Target Audience: {audience}
Goal: {goal}

For each email provide:
- Subject Line
- Preview Text
- Email Body (brief outline)
- Call-to-Action
- Timing (when to send)

Make it professional, engaging, and conversion-focused."""
        
        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'email_sequence': response.text
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/generate-campaign-strategy', methods=['POST'])
def generate_campaign_strategy():
    """Generate a complete campaign strategy"""
    try:
        data = request.json
        business_type = data.get('business_type', '')
        budget = data.get('budget', '')
        goals = data.get('goals', '')
        
        prompt = f"""Create a comprehensive digital marketing campaign strategy:

Business Type: {business_type}
Budget: {budget}
Goals: {goals}

Provide:
1. Campaign Overview
2. Channel Strategy (which platforms and why)
3. Content Strategy
4. Paid Advertising Recommendations
5. Timeline and Milestones
6. Success Metrics
7. Budget Allocation

Format as an executive summary that a client can approve."""
        
        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'campaign_strategy': response.text
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

@app.route('/api/analyze-competitor', methods=['POST'])
def analyze_competitor():
    """Analyze competitor strategy"""
    try:
        data = request.json
        competitor_info = data.get('competitor_info', '')
        industry = data.get('industry', '')
        
        prompt = f"""Analyze this competitor and provide strategic insights:

Industry: {industry}
Competitor Information: {competitor_info}

Provide:
1. Strengths Analysis
2. Weaknesses/Gaps
3. Content Strategy Assessment
4. Opportunities for Differentiation
5. Recommended Counter-Strategies

Be specific and actionable."""
        
        response = model.generate_content(prompt)
        
        return jsonify({
            'success': True,
            'competitor_analysis': response.text
        })
        
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 10000))
    app.run(host='0.0.0.0', port=port, debug=False)
