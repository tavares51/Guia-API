from rest_framework import serializers
from post.models import Post

class PostSerilalizer(serializers.ModelSerializer):
    #conteudo = serializers.SerializerMethodField()

    def get_conteudo(self, instance):
        from django.utils.safestring import mark_safe
        return mark_safe(instance.conteudo)

    class Meta:
        model = Post
        fields = '__all__'
