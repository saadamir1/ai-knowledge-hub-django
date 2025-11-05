from django.core.management.base import BaseCommand
from django.conf import settings
from apps.prompts.bedrock_utils import BedrockClient

class Command(BaseCommand):
    help = 'Test AWS Bedrock connection'
    
    def handle(self, *args, **options):
        if not settings.USE_BEDROCK:
            self.stdout.write(
                self.style.WARNING('Bedrock is disabled. Set USE_BEDROCK=True in .env')
            )
            return
        
        try:
            client = BedrockClient()
            
            # Test text generation
            self.stdout.write('Testing text generation...')
            response = client.generate_text("What is artificial intelligence?", max_tokens=100)
            self.stdout.write(f"Response: {response[:100]}...")
            
            # Test embeddings
            self.stdout.write('Testing embeddings...')
            embeddings = client.generate_embeddings("This is a test sentence.")
            self.stdout.write(f"Embeddings length: {len(embeddings)}")
            
            self.stdout.write(
                self.style.SUCCESS('Bedrock connection successful!')
            )
            
        except Exception as e:
            self.stdout.write(
                self.style.ERROR(f'Bedrock connection failed: {str(e)}')
            )