from django import forms
from .models import Task

class TaskForm(forms.ModelForm):
    class Meta:
        model = Task
        fields = ('title', 'description', 'is_done')
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Введите название задачи'}),
            'description': forms.TextInput(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Введите описание (необязательно)'}),
            'is_done': forms.CheckboxInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'title': 'Название задачи',
            'description': 'Описание',
            'is_done': 'Выполнено',
        }