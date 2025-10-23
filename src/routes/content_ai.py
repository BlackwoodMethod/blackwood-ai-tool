from flask import Blueprint, request, jsonify
from openai import OpenAI
import os
import json
from datetime import datetime

content_ai_bp = Blueprint('content_ai', __name__)

# Initialize OpenAI client
client = OpenAI()

@content_ai_bp.route('/generate-content', methods=['POST'])
def generate_content():
    """
    Generate marketing content using OpenAI GPT models
    
    Expected JSON payload:
    {
        "content_type": "email" | "social" | "blog" | "ad_copy",
        "topic": "string",
        "target_audience": "string", 
        "tone": "professional" | "casual" | "friendly" | "authoritative",
        "key_points": ["point1", "point2", "point3"],
        "brand_voice": "string (optional)",
        "length": "short" | "medium" | "long"
    }
    """
    try:
        data = request.get_json()
        
        # Validate required fields
        required_fields = ['content_type', 'topic', 'target_audience', 'tone']
        for field in required_fields:
            if field not in data:
                return jsonify({'error': f'Missing required field: {field}'}), 400
        
        # Extract parameters
        content_type = data['content_type']
        topic = data['topic']
        target_audience = data['target_audience']
        tone = data['tone']
        key_points = data.get('key_points', [])
        brand_voice = data.get('brand_voice', '')
        length = data.get('length', 'medium')
        
        # Build the prompt based on content type
        prompt = build_content_prompt(
            content_type, topic, target_audience, tone, 
            key_points, brand_voice, length
        )
        
        # Generate content using OpenAI
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {
                    "role": "system", 
                    "content": "You are an expert marketing copywriter specializing in creating high-converting content for established businesses. Your writing is professional, engaging, and always focused on driving business results."
                },
                {"role": "user", "content": prompt}
            ],
            max_tokens=1500,
            temperature=0.7
        )
        
        generated_content = response.choices[0].message.content
        
        # Prepare response
        result = {
            'success': True,
            'content': generated_content,
            'metadata': {
                'content_type': content_type,
                'topic': topic,
                'target_audience': target_audience,
                'tone': tone,
                'generated_at': datetime.now().isoformat(),
                'word_count': len(generated_content.split()),
                'model_used': 'gpt-4o-mini'
            }
        }
        
        return jsonify(result), 200
        
    except Exception as e:
        return jsonify({
            'success': False,
            'error': str(e)
        }), 500

def build_content_prompt(content_type, topic, target_audience, tone, key_points, brand_voice, length):
    """Build a detailed prompt for content generation"""
    
    # Length specifications
    length_specs = {
        'short': '50-150 words',
        'medium': '150-300 words', 
        'long': '300-500 words'
    }
    
    # Content type specific instructions
    content_instructions = {
        'email': {
            'format': 'Email format with subject line, greeting, body, and call-to-action',
            'focus': 'Focus on engagement and driving action. Include a clear subject line and compelling CTA.'
        },
        'social': {
            'format': 'Social media post format',
            'focus': 'Make it engaging and shareable. Include relevant hashtags if appropriate.'
        },
        'blog': {
            'format': 'Blog post format with headline and structured content',
            'focus': 'Provide valuable insights and establish thought leadership.'
        },
        'ad_copy': {
            'format': 'Advertisement copy with headline and persuasive body',
            'focus': 'Focus on benefits, create urgency, and include a strong call-to-action.'
        }
    }
    
    instruction = content_instructions.get(content_type, content_instructions['email'])
    
    prompt = f"""
Create {content_type} content with the following specifications:

TOPIC: {topic}
TARGET AUDIENCE: {target_audience}
TONE: {tone}
LENGTH: {length_specs[length]}

FORMAT REQUIREMENTS:
{instruction['format']}

FOCUS:
{instruction['focus']}
"""
    
    if key_points:
        prompt += f"\nKEY POINTS TO INCLUDE:\n"
        for i, point in enumerate(key_points, 1):
            prompt += f"{i}. {point}\n"
    
    if brand_voice:
        prompt += f"\nBRAND VOICE GUIDELINES:\n{brand_voice}\n"
    
    prompt += """
ADDITIONAL REQUIREMENTS:
- Write for established companies with $1M+ revenue
- Focus on measurable business outcomes
- Maintain professional credibility
- Include specific, actionable elements
- Avoid generic marketing language
- Make it results-oriented and value-focused

Generate the content now:
"""
    
    return prompt

@content_ai_bp.route('/content-templates', methods=['GET'])
def get_content_templates():
    """Get predefined content templates for different use cases"""
    
    templates = {
        'email_templates': [
            {
                'name': 'Product Launch Email',
                'description': 'Announce new products or services to existing customers',
                'suggested_tone': 'professional',
                'key_points': ['Product benefits', 'Launch date', 'Special offer', 'Next steps']
            },
            {
                'name': 'Lead Nurturing Email',
                'description': 'Follow up with prospects and provide value',
                'suggested_tone': 'friendly',
                'key_points': ['Relevant insights', 'Case study', 'Soft CTA', 'Contact information']
            },
            {
                'name': 'Customer Success Story',
                'description': 'Share client achievements and build credibility',
                'suggested_tone': 'authoritative',
                'key_points': ['Client challenge', 'Solution provided', 'Results achieved', 'How others can benefit']
            }
        ],
        'social_templates': [
            {
                'name': 'Thought Leadership Post',
                'description': 'Share industry insights and expertise',
                'suggested_tone': 'authoritative',
                'key_points': ['Industry trend', 'Expert perspective', 'Actionable advice', 'Engagement question']
            },
            {
                'name': 'Company Update',
                'description': 'Share company news and milestones',
                'suggested_tone': 'professional',
                'key_points': ['Achievement/update', 'Impact on customers', 'Future plans', 'Thank you message']
            }
        ],
        'blog_templates': [
            {
                'name': 'How-To Guide',
                'description': 'Educational content that provides step-by-step guidance',
                'suggested_tone': 'professional',
                'key_points': ['Problem identification', 'Step-by-step solution', 'Best practices', 'Common mistakes to avoid']
            },
            {
                'name': 'Industry Analysis',
                'description': 'Deep dive into industry trends and implications',
                'suggested_tone': 'authoritative',
                'key_points': ['Current state', 'Emerging trends', 'Business implications', 'Action recommendations']
            }
        ]
    }
    
    return jsonify(templates), 200

@content_ai_bp.route('/health', methods=['GET'])
def health_check():
    """Health check endpoint"""
    return jsonify({
        'status': 'healthy',
        'service': 'Blackwood Method Content AI',
        'timestamp': datetime.now().isoformat()
    }), 200

