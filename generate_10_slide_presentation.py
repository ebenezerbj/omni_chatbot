#!/usr/bin/env python3
"""
Professional PowerPoint Presentation Generator for Amantin Kasei Banking Chatbot
Creates a comprehensive 10-slide presentation with all research components condensed
"""

from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os

def create_presentation():
    """Create comprehensive 10-slide PowerPoint presentation for Amantin Kasei Banking Chatbot"""
    
    # Create presentation
    prs = Presentation()
    
    # Define brand colors
    amantin_blue = RGBColor(0, 51, 102)  # Dark blue
    amantin_gold = RGBColor(218, 165, 32)  # Gold accent
    text_dark = RGBColor(51, 51, 51)  # Dark gray text
    
    # Slide 1: Title Slide
    slide_layout = prs.slide_layouts[0]  # Title slide layout
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    
    title.text = "Amantin Kasei Banking Chatbot"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    title.text_frame.paragraphs[0].font.size = Pt(44)
    title.text_frame.paragraphs[0].font.bold = True
    
    subtitle.text = "AI-Powered Banking Assistant with Android Integration\n\nComprehensive Customer Service Solution\nResearch & Development Project"
    subtitle.text_frame.paragraphs[0].font.color.rgb = text_dark
    subtitle.text_frame.paragraphs[0].font.size = Pt(20)
    
    # Slide 2: Introduction & Research Components
    slide_layout = prs.slide_layouts[1]  # Title and content layout
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Introduction & Research Scope"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """We propose to develop the Amantin Kasei Banking Chatbot, an innovative AI-powered solution that will revolutionize customer service in the banking industry. This comprehensive system will integrate across web and Android platforms, providing 24/7 intelligent support with both text and voice interaction capabilities.

Research Components:
• Natural Language Processing (NLP) for banking intent recognition and classification
• Machine Learning algorithms for conversational AI in financial services
• Voice Commands Integration: Speech-to-text and text-to-speech for hands-free banking
• Cross-platform User Experience (UX) research and mobile banking behavior analysis
• Security frameworks and performance optimization for real-time processing
• Integration methodologies for legacy banking systems with modern AI solutions"""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(15)
        paragraph.font.color.rgb = text_dark
    
    # Slide 3: Literature Review & Research Gaps
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Literature Review & Identified Gaps"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """Existing Banking Chatbots:
• Bank of America's "Erica", JPMorgan's "Amy", Wells Fargo's "Fargo", Capital One's "Eno"
• HDFC Bank's "EVA", Standard Chartered's trade finance chatbot

Critical Research Gaps Identified:
• Limited Cross-Platform Integration: Most operate in isolation without web-mobile sync
• Shallow Conversational AI: Basic keyword matching vs. deep contextual understanding
• Poor Offline Capabilities: Complete internet dependency for basic information
• Inadequate Personalization: Generic responses without user behavior learning
• Scalability Issues: Performance degradation under high concurrent loads
• Limited Analytics: Poor insights into customer interaction optimization"""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(14)
        paragraph.font.color.rgb = text_dark

    # Slide 4: Problem Statement & Aim
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Problem Statement & Project Aim"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """Traditional Banking Challenges:
• Limited customer service hours and long waiting times for basic inquiries
• Inconsistent information delivery and high operational support costs
• Limited branch accessibility affecting rural customers
• Complex navigation through multiple service departments

Project Aim:
To develop an intelligent banking chatbot system that will provide comprehensive 24/7 customer service automation for Amantin Kasei Bank, delivering accurate and consistent banking information across web and Android platforms while significantly reducing operational costs and enhancing customer satisfaction through instant, reliable responses."""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(15)
        paragraph.font.color.rgb = text_dark

    # Slide 5: Objectives & Innovation
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Objectives & Our Innovation"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """Technical Objectives:
• Design intelligent NLP-based intent recognition with comprehensive banking knowledge database
• Create responsive web interface and native Android application with cross-platform consistency
• Establish secure data management, user authentication, and comprehensive testing framework

Novel Contributions:
• Advanced NLP Integration: OpenAI GPT-powered understanding with 34+ specialized banking intents
• Voice Commands Integration: Speech-to-text and text-to-speech for hands-free banking accessibility
• Seamless Cross-Platform Architecture: Real-time web-Android synchronization
• Offline-First Mobile Design: Local SQLite caching for basic banking information accessibility
• Enhanced Security Framework: Multi-layer biometric authentication with encryption protocols
• Scalable Microservices: Docker containerization with load balancing for high availability"""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(14)
        paragraph.font.color.rgb = text_dark
    
    # Slide 6: Methodology - System Architecture
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Methodology - System Architecture"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """Technical Framework:
• Backend: Flask-based architecture with modular service design and MySQL database
• APIs: RESTful endpoints for seamless frontend integration with Redis caching
• Infrastructure: Microservices architecture with Docker containerization and load balancing

AI & Data Processing:
• NLTK-powered natural language processing for intent recognition
• OpenAI GPT integration for advanced conversational capabilities
• Voice Processing: SpeechRecognition and pyttsx3 for speech-to-text and text-to-speech
• Comprehensive banking knowledge base with 11+ categories and 34+ specialized intents
• Machine learning algorithms for continuous improvement and pattern matching
• Web scraping integration for real-time information updates"""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(15)
        paragraph.font.color.rgb = text_dark
    
    # Slide 7: Methodology - Android Integration
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Methodology - Android Development"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """Mobile Platform Strategy:
• Native Android development using Kotlin/Java frameworks with Material Design
• RESTful API integration for real-time backend communication
• Local SQLite database for offline banking information access
• Push notification system for important banking alerts and updates
• Biometric authentication for enhanced security measures
• Progressive Web App (PWA) capabilities for broader device support

Cross-Platform Features:
• Real-time synchronization between web and mobile platforms
• Voice command integration for hands-free mobile banking operations
• Consistent user interface and experience across all touchpoints
• Optimized performance for various Android device specifications
• Accessibility features for diverse user needs and inclusive design"""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(15)
        paragraph.font.color.rgb = text_dark
    
    # Slide 8: Expected Outcomes - System Performance
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Expected Outcomes - Performance & Impact"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """System Performance Outcomes:
• 24/7 automated customer service reducing response times by 90%
• 95%+ accuracy in banking query resolution and information delivery
• Scalable system capable of handling 1000+ concurrent users
• Significant reduction in operational costs through intelligent automation
• Seamless integration with existing banking infrastructure

Mobile & User Experience Benefits:
• Increased customer engagement through mobile accessibility (50%+ improvement in utilization)
• Voice command accessibility enhancing user experience for visually impaired and hands-free operations
• Enhanced user experience with intuitive interface and offline capabilities
• Real-time notifications and secure mobile authentication reducing fraud risks
• Cross-platform synchronization ensuring service continuity and consistency"""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(15)
        paragraph.font.color.rgb = text_dark
    
    # Slide 9: Implementation Timeline & Analytics
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Implementation & Analytics Framework"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """Development Phases:
• Phase 1: Backend architecture, database design, and API development (Weeks 1-4)
• Phase 2: NLP integration, intent recognition, and knowledge base implementation (Weeks 5-8)
• Phase 3: Web interface development and OpenAI integration (Weeks 9-12)
• Phase 4: Android application development and cross-platform integration (Weeks 13-16)
• Phase 5: Security implementation, testing, and deployment (Weeks 17-20)

Analytics & Continuous Improvement:
• Real-time dashboard for customer interaction patterns and service optimization
• Machine learning algorithms for adaptive responses and personalization
• Comprehensive reporting system for operational efficiency measurement
• User feedback integration for continuous system enhancement"""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(15)
        paragraph.font.color.rgb = text_dark
    
    # Slide 10: Conclusion & Future Vision
    slide = prs.slides.add_slide(slide_layout)
    
    title = slide.shapes.title
    content = slide.placeholders[1]
    
    title.text = "Conclusion & Future Vision"
    title.text_frame.paragraphs[0].font.color.rgb = amantin_blue
    
    content.text = """Project Impact & Significance:
This comprehensive research project will revolutionize banking customer service through AI automation, addressing all identified gaps in current solutions. Our innovative cross-platform architecture will establish new standards for banking chatbot technology.

Key Contributions:
• Novel integration of advanced NLP with comprehensive banking knowledge systems
• First-of-its-kind seamless web-Android banking chatbot with offline capabilities
• Scalable microservices architecture ready for future banking innovations
• Enhanced security framework with biometric authentication integration

Future Vision:
The successful implementation will position Amantin Kasei as a leader in banking innovation, providing foundation for advanced financial services, digital transformation, and our commitment to excellence in modern banking technology solutions."""
    
    for paragraph in content.text_frame.paragraphs:
        paragraph.font.size = Pt(16)
        paragraph.font.color.rgb = text_dark
    
    # Save presentation
    output_path = "Amantin_Kasei_Banking_Project_10_Slides.pptx"
    prs.save(output_path)
    
    print(f"✅ Professional presentation created successfully!")
    print(f"📁 File saved as: {output_path}")
    print(f"📊 Total slides: {len(prs.slides)}")
    print(f"🎯 Ready for download and presentation use")
    
    return output_path

if __name__ == "__main__":
    print("🚀 Generating Amantin Kasei Banking Chatbot 10-Slide Presentation...")
    print("=" * 60)
    
    try:
        presentation_file = create_presentation()
        
        print("\n" + "=" * 60)
        print("📋 CONDENSED RESEARCH PRESENTATION SUMMARY:")
        print("=" * 60)
        print("✅ Title: Amantin Kasei Banking Chatbot")
        print("✅ Total Slides: 10 comprehensive slides")
        print("✅ Research Components: ✓ Included")
        print("✅ Literature Review: ✓ Banking implementations")
        print("✅ Research Gaps: ✓ Critical limitations identified")
        print("✅ Innovation: ✓ Novel contributions outlined")
        print("✅ Implementation: ✓ Timeline and analytics included")
        print("✅ Focus: Android integration & academic research")
        print("✅ Format: Professional PowerPoint (.pptx)")
        print("✅ Status: Ready for academic presentation")
        print("=" * 60)
        
    except Exception as e:
        print(f"❌ Error creating presentation: {str(e)}")
