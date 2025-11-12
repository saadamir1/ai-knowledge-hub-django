import boto3
import json
import time
from django.conf import settings
from botocore.exceptions import ClientError

class BedrockClient:
    def __init__(self):
        if settings.USE_BEDROCK:
            self.client = boto3.client(
                'bedrock-runtime',
                aws_access_key_id=settings.AWS_ACCESS_KEY_ID,
                aws_secret_access_key=settings.AWS_SECRET_ACCESS_KEY,
                region_name=settings.AWS_REGION
            )
        else:
            self.client = None
    
    def generate_text(self, prompt, max_tokens=500):
        """Generate text using Claude model"""
        if not self.client:
            raise Exception("Bedrock not configured")
        
        try:
            # Claude v3 format
            body = {
                "anthropic_version": "bedrock-2023-05-31",
                "max_tokens": max_tokens,
                "messages": [
                    {
                        "role": "user",
                        "content": prompt
                    }
                ],
                "temperature": 0.7,
                "top_p": 0.9
            }
            
            response = self.client.invoke_model(
                modelId=settings.BEDROCK_MODEL,
                body=json.dumps(body)
            )
            
            result = json.loads(response['body'].read())
            return result.get('content', [{}])[0].get('text', '').strip()
            
        except ClientError as e:
            raise Exception(f"Bedrock error: {str(e)}")
    
    def generate_embeddings(self, text):
        """Generate embeddings using Titan model"""
        if not self.client:
            raise Exception("Bedrock not configured")
        
        try:
            body = {
                "inputText": text[:8000]  # Limit text length
            }
            
            response = self.client.invoke_model(
                modelId="amazon.titan-embed-text-v1",
                body=json.dumps(body)
            )
            
            result = json.loads(response['body'].read())
            return result.get('embedding', [])
            
        except ClientError as e:
            raise Exception(f"Embedding error: {str(e)}")

def bedrock_summarize_text(text):
    """Summarize text using Bedrock Claude"""
    client = BedrockClient()
    
    prompt = f"""Please provide a concise summary of the following text in 2-3 sentences:

{text[:3000]}

Summary:"""
    
    try:
        return client.generate_text(prompt, max_tokens=200)
    except Exception as e:
        return f"Error generating summary: {str(e)}"

def bedrock_answer_question(question, context_docs):
    """Answer question using Bedrock with document context"""
    client = BedrockClient()
    
    # Build context from documents
    context = ""
    for doc in context_docs[:3]:  # Limit to 3 docs
        if doc.content:
            context += f"Document: {doc.title}\n{doc.content[:1000]}\n\n"
    
    if not context:
        return "No documents provided for context."
    
    prompt = f"""Based on the following documents, please answer the question. If the answer is not in the documents, say so.

Context:
{context}

Question: {question}

Answer:"""
    
    try:
        return client.generate_text(prompt, max_tokens=300)
    except Exception as e:
        return f"Error generating answer: {str(e)}"

def generate_document_embeddings(document):
    """Generate and store embeddings for a document"""
    if not settings.USE_BEDROCK or not document.content:
        return None
    
    client = BedrockClient()
    
    try:
        embeddings = client.generate_embeddings(document.content)
        document.embedding = embeddings
        document.save()
        return embeddings
    except Exception as e:
        print(f"Error generating embeddings: {str(e)}")
        return None