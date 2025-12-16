from django import forms
from photo.models import Photo

# PhotoForm 클래스 => 아래의 필드 값을 입력으로 받는 폼
class PhotoForm(forms.ModelForm):
    class Meta:
        model = Photo
        fields = (
            'title',
            'author',
            'image',
            'description',
            'price',
        )
