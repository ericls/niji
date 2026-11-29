from rest_framework import viewsets
from rest_framework.authentication import SessionAuthentication
from rest_framework.permissions import IsAdminUser
from niji.models import Topic, Post
from niji.serializers import TopicSerializer, PostSerializer


class SessionAuthenticationExemptCSRF(SessionAuthentication):

    def enforce_csrf(self, request):
        return


class TopicApiView(viewsets.ModelViewSet):
    authentication_classes = (SessionAuthenticationExemptCSRF,)
    permission_classes = (IsAdminUser,)
    queryset = Topic.objects.all()
    serializer_class = TopicSerializer


class PostApiView(viewsets.ModelViewSet):
    authentication_classes = (SessionAuthenticationExemptCSRF,)
    permission_classes = (IsAdminUser,)
    queryset = Post.objects.all()
    serializer_class = PostSerializer
