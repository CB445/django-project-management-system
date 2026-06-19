from django import forms
from supply_chain.models import CouncilProject, Councillor, Ward

class CouncilProjectForm(forms.ModelForm):
    class Meta:
        model = CouncilProject
        fields = ['title', 'slug', 'description', 'status', 'councillor', 'ward', 'budget', 'start_date', 'end_date']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter project title'}),
            'slug': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'project-slug'}),
            'description': forms.Textarea(attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Describe the project...'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
            'councillor': forms.Select(attrs={'class': 'form-control'}),
            'ward': forms.Select(attrs={'class': 'form-control'}),
            'budget': forms.NumberInput(attrs={'class': 'form-control', 'step': '0.01', 'placeholder': '0.00'}),
            'start_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
            'end_date': forms.DateInput(attrs={'class': 'form-control', 'type': 'date'}),
        }
        labels = {
            'title': 'Project Title',
            'slug': 'Project Slug',
            'description': 'Project Description',
            'status': 'Project Status',
            'councillor': 'Councillor in Charge',
            'ward': 'Ward',
            'budget': 'Budget (£)',
            'start_date': 'Start Date',
            'end_date': 'End Date',
        }