from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import QueryLog
from .serializers import QueryLogSerializer
from django.views.generic import TemplateView

import sys
import os

# Add the AI core directory to the path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from ai_core.language_processor import LanguageProcessor
from ai_core.code_assistant import CodeAssistant
from ai_core.security_advisor import SecurityAdvisor
from ai_core.content_creator import ContentCreator
from ai_core.learning_tutor import LearningTutor
from ai_core.creative_generator import CreativeGenerator
from ai_core.web_search import WebSearch

class AIQueryAPIView(APIView):
    def post(self, request):
        query = request.data.get('query', '')
        if not query:
            return Response({'error': 'Query parameter is required.'}, status=status.HTTP_400_BAD_REQUEST)
        
        # Initialize AI modules
        language_processor = LanguageProcessor()
        code_assistant = CodeAssistant()
        security_advisor = SecurityAdvisor()
        content_creator = ContentCreator()
        learning_tutor = LearningTutor()
        creative_generator = CreativeGenerator()
        web_search = WebSearch()
        
        # Analyze intent
        intent = language_processor.analyze_intent(query)
        
        # Route query to appropriate module
        if intent == 'code_assistance':
            result = code_assistant.process_query(query)
        elif intent == 'cybersecurity':
            result = security_advisor.process_query(query)
        elif intent == 'content_creation':
            result = content_creator.process_query(query)
        elif intent == 'learning':
            result = learning_tutor.process_query(query)
        elif intent == 'creative':
            result = creative_generator.process_query(query)
        elif intent == 'real_time_info':
            result = web_search.process_query(query)
        else:
            result = language_processor.process_query(query)
        
        # Save query and response to database
        QueryLog.objects.create(query_text=query, response_text=result.get('answer', ''))
        
        return Response(result)

class IndexView(TemplateView):
    template_name = "api/index.html"
