from django.shortcuts import render, get_object_or_404
from .models import Announcement

def home(request):
    return render(request, 'valera/index.html')

def announcement_list(request):
    announcements = Announcement.objects.all().order_by('-created_at')
    return render(request, 'valera/announcements_list.html', {'announcements': announcements})

def announcement_detail(request, id):
    announcement = get_object_or_404(Announcement, pk=id)
    return render(request, 'valera/announcement_detail.html', {'announcement': announcement})