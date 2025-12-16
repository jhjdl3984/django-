from django.shortcuts import render, get_object_or_404, redirect
from photo.models import Photo
from photo.forms import PhotoForm

# Create your views here.
def photo_list(request):
    photos = Photo.objects.all()
    return render(request, 'photo/photo_list.html', {'photos': photos})

def photo_detail(request, pk):
    photo = get_object_or_404(Photo, pk=pk)
    return render(request, 'photo/photo_detail.html', {'photo': photo})

# 사진 추가
def photo_post(request):
    # POST 요청 => photo_post.html의 폼에 있는 버튼을 눌렀을 때
    if request.method == 'POST':
        # 사용자 입력 데이터(request.POST)를 폼 설계도(PhotoForm)에 넣어서 form라는 폼 객체를 만들어 검증
        form = PhotoForm(request.POST)

        # .is_valid => 사용자가 보낸 폼 데이터가 폼에 맞춰 잘 작성됐는지 검사
        if form.is_valid():
            # commit=False => 아직 DB에 저장하지 말고, 객체만 만듦
            photo = form.save(commit=False)
            photo.save()    # .save() => DB에 저장 (이때, photo.pk 생성)

            # pk=photo.pk => 방금 저장된 글의 id
            return redirect('photo_detail', pk=photo.pk)
        
    else:
        form = PhotoForm()

    return render(request, 'photo/photo_post.html', {'form': form})

# 사진 수정
def photo_edit(request, pk):
    photo = get_object_or_404(Photo, pk=pk)

    # 들어온 요청이 GET인지 POST인지 판단
    if request.method == 'POST':
        
        # instance => 이미 DB에 존재하는 모델 객체
        # instance 없으면 => 새 글 생성 / instance 있으면 => 있는 것을 수정
        form = PhotoForm(request.POST, instance=photo)      # => 이미 존재하는 photo 객체를 요청받은 폼 데이터로 덮어씀
        if form.is_valid():
            photo = form.save(commit=False)
            photo.save()    
            return redirect('photo_detail', pk=photo.pk)
        
    else:
        form = PhotoForm(instance=photo)
        
    return render(request, 'photo/photo_post.html', {'form': form})