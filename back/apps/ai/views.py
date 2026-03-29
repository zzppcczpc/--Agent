"""
AI 服务视图
"""
import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated
from django.conf import settings


class AIChatView(APIView):
    """AI 智能问答接口"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """
        处理 AI 问答请求
        """
        try:
            # 获取用户消息
            message = request.data.get('message')
            if not message:
                return Response(
                    {'error': '消息不能为空'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # 获取用户ID
            user_id = str(request.user.uid)
            
            # 调用 AI 服务
            ai_service_url = getattr(settings, 'AI_SERVICE_URL', 'http://localhost:8001')
            response = requests.post(
                f'{ai_service_url}/api/ai/chat',
                json={
                    'user_id': user_id,
                    'message': message
                },
                timeout=30
            )
            
            if response.status_code == 200:
                return Response(response.json())
            else:
                return Response(
                    {'error': 'AI 服务调用失败'},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
                
        except requests.exceptions.Timeout:
            return Response(
                {'error': 'AI 服务响应超时'},
                status=status.HTTP_504_GATEWAY_TIMEOUT
            )
        except requests.exceptions.RequestException as e:
            return Response(
                {'error': f'AI 服务连接失败: {str(e)}'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        except Exception as e:
            return Response(
                {'error': f'服务器错误: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )


class AIAssistantView(APIView):
    """AI 智能助手接口（Agent）"""
    permission_classes = [IsAuthenticated]
    
    def post(self, request):
        """
        处理 AI 助手请求
        """
        try:
            # 获取用户消息
            message = request.data.get('message')
            if not message:
                return Response(
                    {'error': '消息不能为空'},
                    status=status.HTTP_400_BAD_REQUEST
                )
            
            # 获取用户ID和token
            user_id = str(request.user.uid)
            # 从请求头获取 JWT token
            auth_header = request.META.get('HTTP_AUTHORIZATION', '')
            token = auth_header.replace('JWT ', '') if auth_header.startswith('JWT ') else ''
            
            # 调用 AI 服务
            ai_service_url = getattr(settings, 'AI_SERVICE_URL', 'http://localhost:8001')
            response = requests.post(
                f'{ai_service_url}/api/ai/assistant',
                json={
                    'user_id': user_id,
                    'message': message,
                    'token': token  # 传递 token 给 FastAPI
                },
                timeout=60  # Agent 可能需要更长时间
            )
            
            if response.status_code == 200:
                return Response(response.json())
            else:
                return Response(
                    {'error': 'AI 服务调用失败'},
                    status=status.HTTP_500_INTERNAL_SERVER_ERROR
                )
                
        except requests.exceptions.Timeout:
            return Response(
                {'error': 'AI 服务响应超时'},
                status=status.HTTP_504_GATEWAY_TIMEOUT
            )
        except requests.exceptions.RequestException as e:
            return Response(
                {'error': f'AI 服务连接失败: {str(e)}'},
                status=status.HTTP_503_SERVICE_UNAVAILABLE
            )
        except Exception as e:
            return Response(
                {'error': f'服务器错误: {str(e)}'},
                status=status.HTTP_500_INTERNAL_SERVER_ERROR
            )
