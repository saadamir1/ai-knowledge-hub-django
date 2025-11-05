from rest_framework import status, generics
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from .models import PromptSession, Query
from .serializers import PromptSessionSerializer, CreateQuerySerializer, QuerySerializer
from apps.documents.models import Document
from .ai_utils import mock_answer_question, mock_summarize_text, get_processing_time
import time

class PromptSessionListView(generics.ListCreateAPIView):
    serializer_class = PromptSessionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return PromptSession.objects.filter(user=self.request.user)
    
    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class PromptSessionDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = PromptSessionSerializer
    permission_classes = [IsAuthenticated]
    
    def get_queryset(self):
        return PromptSession.objects.filter(user=self.request.user)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def ask_question(request):
    """Ask a question about documents"""
    serializer = CreateQuerySerializer(data=request.data, context={'request': request})
    
    if not serializer.is_valid():
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    data = serializer.validated_data
    query_text = data['query_text']
    document_ids = data.get('document_ids', [])
    session_id = data.get('session_id')
    
    # Get or create session
    if session_id:
        session = get_object_or_404(PromptSession, id=session_id, user=request.user)
    else:
        session = PromptSession.objects.create(
            user=request.user,
            title=query_text[:50] + "..." if len(query_text) > 50 else query_text
        )
    
    # Get documents
    documents = Document.objects.filter(id__in=document_ids, user=request.user) if document_ids else []
    
    # Process with mock AI
    start_time = time.time()
    response_text = mock_answer_question(query_text, documents)
    processing_time = get_processing_time()
    
    # Create query record
    query = Query.objects.create(
        session=session,
        query_text=query_text,
        response_text=response_text,
        model_used='mock-ai',
        processing_time=processing_time
    )
    
    # Add documents to query
    if documents:
        query.documents.set(documents)
    
    return Response({
        'query': QuerySerializer(query).data,
        'session': PromptSessionSerializer(session).data
    }, status=status.HTTP_201_CREATED)

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def summarize_document(request, pk):
    """Generate summary for a document"""
    document = get_object_or_404(Document, pk=pk, user=request.user)
    
    if not document.content:
        return Response({'error': 'Document has no content to summarize'}, 
                       status=status.HTTP_400_BAD_REQUEST)
    
    # Generate summary using mock AI
    summary = mock_summarize_text(document.content)
    
    # Update document
    document.summary = summary
    document.save()
    
    return Response({
        'id': document.id,
        'title': document.title,
        'summary': summary
    })

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def session_queries(request, pk):
    """Get all queries in a session"""
    session = get_object_or_404(PromptSession, pk=pk, user=request.user)
    queries = session.queries.all()
    return Response(QuerySerializer(queries, many=True).data)