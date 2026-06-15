from django.db import models
from services.models import Service
from account.models import User

class Conversation(models.Model):
    service = models.ForeignKey(Service,related_name='conversations',on_delete=models.CASCADE)
    members = models.ManyToManyField(User,related_name='conversations')
    created_at = models.DateTimeField(auto_now_add=True)



class ConversationMessage(models.Model):
    conversation = models.ForeignKey(Conversation,related_name='messages',on_delete=models.CASCADE)
    sender = models.ForeignKey(User,related_name='sent_messages',on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['created_at']

    def __str__(self):
        return f"{self.sender.username}: {self.content[:30]}"