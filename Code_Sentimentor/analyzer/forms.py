from django import forms
import ast

class CodeSnippetForm(forms.Form):
    code = forms.CharField(
        widget=forms.Textarea(attrs={
            'placeholder': 'Paste your Python code here...',
            'rows': 15,
            'cols': 80,
            'class': 'code-input'
        }),
        label='Python Code',
        required=True
    )

    def clean_code(self):
        code = self.cleaned_data['code']
        if not code.strip():
            raise forms.ValidationError("Code cannot be empty.")
        try:
            ast.parse(code)
        except SyntaxError as e:
            raise forms.ValidationError(f"Invalid Python syntax: {e}")
        return code