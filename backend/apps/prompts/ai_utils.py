import re
import time
from collections import Counter
from django.conf import settings

def mock_summarize_text(text, max_length=200):
    """Mock text summarization using simple extraction"""
    if not text or len(text) < 50:
        return "Text too short to summarize."
    
    # Simple sentence extraction
    sentences = re.split(r'[.!?]+', text)
    sentences = [s.strip() for s in sentences if len(s.strip()) > 20]
    
    if not sentences:
        return "Unable to generate summary."
    
    # Take first and most important sentences
    summary_sentences = sentences[:3]
    summary = '. '.join(summary_sentences)
    
    if len(summary) > max_length:
        summary = summary[:max_length] + "..."
    
    return summary

def mock_answer_question(question, context_docs):
    """Mock Q&A using keyword matching and context"""
    if not context_docs:
        return "Please upload documents first to get answers."
    
    question_lower = question.lower()
    
    # Simple keyword extraction
    keywords = extract_keywords(question_lower)
    
    # Find relevant content
    relevant_content = []
    for doc in context_docs:
        if doc.content:
            content_lower = doc.content.lower()
            matches = sum(1 for keyword in keywords if keyword in content_lower)
            if matches > 0:
                relevant_content.append((doc, matches))
    
    if not relevant_content:
        return "I couldn't find relevant information in your documents."
    
    # Sort by relevance
    relevant_content.sort(key=lambda x: x[1], reverse=True)
    best_doc = relevant_content[0][0]
    
    # Generate simple answer
    if any(word in question_lower for word in ['what', 'define', 'definition']):
        return f"Based on your document '{best_doc.title}': {extract_definition(best_doc.content, keywords)}"
    elif any(word in question_lower for word in ['how', 'steps', 'process']):
        return f"From '{best_doc.title}': {extract_process(best_doc.content)}"
    elif any(word in question_lower for word in ['why', 'reason', 'because']):
        return f"According to '{best_doc.title}': {extract_explanation(best_doc.content, keywords)}"
    else:
        return f"From '{best_doc.title}': {extract_relevant_snippet(best_doc.content, keywords)}"

def extract_keywords(text):
    """Extract important keywords from question"""
    # Remove common words
    stop_words = {'what', 'how', 'why', 'when', 'where', 'is', 'are', 'the', 'a', 'an', 'and', 'or', 'but'}
    words = re.findall(r'\b\w+\b', text.lower())
    return [word for word in words if word not in stop_words and len(word) > 2]

def extract_definition(content, keywords):
    """Extract definition-like content"""
    sentences = re.split(r'[.!?]+', content)
    for sentence in sentences:
        if any(keyword in sentence.lower() for keyword in keywords):
            if any(word in sentence.lower() for word in ['is', 'are', 'means', 'refers']):
                return sentence.strip()[:200] + "..."
    return content[:200] + "..."

def extract_process(content):
    """Extract process or steps"""
    sentences = re.split(r'[.!?]+', content)
    for sentence in sentences:
        if any(word in sentence.lower() for word in ['first', 'step', 'process', 'method']):
            return sentence.strip()[:200] + "..."
    return content[:200] + "..."

def extract_explanation(content, keywords):
    """Extract explanatory content"""
    sentences = re.split(r'[.!?]+', content)
    for sentence in sentences:
        if any(keyword in sentence.lower() for keyword in keywords):
            if any(word in sentence.lower() for word in ['because', 'due', 'reason', 'since']):
                return sentence.strip()[:200] + "..."
    return content[:200] + "..."

def extract_relevant_snippet(content, keywords):
    """Extract most relevant snippet"""
    sentences = re.split(r'[.!?]+', content)
    best_sentence = ""
    max_matches = 0
    
    for sentence in sentences:
        matches = sum(1 for keyword in keywords if keyword in sentence.lower())
        if matches > max_matches:
            max_matches = matches
            best_sentence = sentence.strip()
    
    if best_sentence:
        return best_sentence[:200] + "..."
    return content[:200] + "..."

def get_processing_time():
    """Simulate AI processing time"""
    return round(time.time() % 1 + 0.5, 2)  # Mock 0.5-1.5 seconds