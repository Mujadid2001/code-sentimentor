from django.shortcuts import render
from django.views import View
from django.contrib import messages
import logging
from analyzer.models import CodeSnippet
from analyzer.analysis import analyze_code
from analyzer.forms import CodeSnippetForm

logger = logging.getLogger(__name__)

class CodeAnalysisView(View):
    template_name = 'web/index.html'
    form_class = CodeSnippetForm

    def get(self, request):
        form = self.form_class()
        return render(request, self.template_name, {'form': form})

    def post(self, request):
        form = self.form_class(request.POST)
        if form.is_valid():
            code = form.cleaned_data['code']
            try:
                snippet = CodeSnippet.objects.create(code=code)
                analysis = analyze_code(code)
                logger.info(f"Analyzed code snippet {snippet.id}")
                return render(request, 'web/result.html', {
                    'code': code,
                    'analysis': analysis,
                    'snippet': snippet
                })
            except Exception as e:
                logger.error(f"Error analyzing code: {e}")
                messages.error(request, "An error occurred while analyzing the code.")
                return render(request, self.template_name, {'form': form})
        else:
            messages.error(request, "Please enter valid Python code.")
            return render(request, self.template_name, {'form': form})