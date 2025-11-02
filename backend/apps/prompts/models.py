from django.db import models
from django.conf import settings

class PromptSession(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    title = models.CharField(max_length=200, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-created_at']
    
    def __str__(self):
        return f"Session {self.id} - {self.user.username}"

class Query(models.Model):
    session = models.ForeignKey(PromptSession, on_delete=models.CASCADE, related_name='queries')
    documents = models.ManyToManyField('documents.Document', blank=True)
    query_text = models.TextField()
    response_text = models.TextField(blank=True)
    model_used = models.CharField(max_length=50, default='mock')
    processing_time = models.FloatField(null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['created_at']
    
    def __str__(self):
        return f"Query: {self.query_text[:50]}..."