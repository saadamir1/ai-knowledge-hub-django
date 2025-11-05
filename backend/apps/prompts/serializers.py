from rest_framework import serializers
from .models import PromptSession, Query
from apps.documents.models import Document

class QuerySerializer(serializers.ModelSerializer):
    class Meta:
        model = Query
        fields = ['id', 'query_text', 'response_text', 'model_used', 
                 'processing_time', 'created_at']
        read_only_fields = ['id', 'response_text', 'model_used', 
                           'processing_time', 'created_at']

class PromptSessionSerializer(serializers.ModelSerializer):
    queries = QuerySerializer(many=True, read_only=True)
    query_count = serializers.SerializerMethodField()
    
    class Meta:
        model = PromptSession
        fields = ['id', 'title', 'created_at', 'updated_at', 
                 'queries', 'query_count']
        read_only_fields = ['id', 'created_at', 'updated_at']
    
    def get_query_count(self, obj):
        return obj.queries.count()

class CreateQuerySerializer(serializers.Serializer):
    query_text = serializers.CharField(max_length=1000)
    document_ids = serializers.ListField(
        child=serializers.IntegerField(),
        required=False,
        allow_empty=True
    )
    session_id = serializers.IntegerField(required=False)
    
    def validate_document_ids(self, value):
        user = self.context['request'].user
        if value:
            docs = Document.objects.filter(id__in=value, user=user)
            if len(docs) != len(value):
                raise serializers.ValidationError("Some documents not found")
        return value