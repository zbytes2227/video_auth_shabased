import hashlib
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .forms import VideoUploadForm
from .models import Video

def compute_sha256(file):
    sha = hashlib.sha256()
    for chunk in file.chunks():
        sha.update(chunk)
    return sha.hexdigest()

@login_required
def upload_video(request):
    if request.method == 'POST':
        form = VideoUploadForm(request.POST, request.FILES)
        if form.is_valid():
            uploaded_file = request.FILES['file']
            hash_value = compute_sha256(uploaded_file)

            # Check duplicate
            if Video.objects.filter(sha256=hash_value).exists():
                status = "Duplicate"
            else:
                status = "Verified"

            Video.objects.create(
                user=request.user,
                file=uploaded_file,
                sha256=hash_value,
                status=status
            )

            return redirect('video_list')

    else:
        form = VideoUploadForm()

    return render(request, 'videos/upload.html', {'form': form})

@login_required
def video_list(request):
    videos = Video.objects.filter(user=request.user)
    return render(request, 'videos/list.html', {'videos': videos})
