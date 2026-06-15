from django.contrib.auth.decorators import login_required
from django.shortcuts import render, get_object_or_404, redirect
from .models import Conversation, ConversationMessage
from .forms import ConversationMessageForm
from services.models import Service


@login_required
def inbox(request):
    conversations = request.user.conversations.all()

    return render(request, 'inbox.html', {'conversations': conversations})


@login_required
def detail(request, pk):
    conversation = get_object_or_404(Conversation,pk=pk,members=request.user)

    if request.method == 'POST':
        form = ConversationMessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.conversation = conversation
            message.sender = request.user
            message.save()

            return redirect('conversation:detail',pk=conversation.id)
    else:
        form = ConversationMessageForm()

    conversation.messages.exclude(sender=request.user).update(is_read=True)

    return render(request, 'detail.html', {'conversation': conversation,'form': form})

@login_required
def start_conversation(request, service_id):
    service = get_object_or_404(Service, pk=service_id)

    if request.user == service.seller:
        return redirect('conversation:detail', pk=service.id)

    conversation = Conversation.objects.filter(service=service,members=request.user).filter(members=service.seller).first()

    if not conversation:
        conversation = Conversation.objects.create(
            service=service
        )

        conversation.members.add(
            request.user,
            service.seller
        )

    return redirect(
        'conversation:detail',
        pk=conversation.id
    )
