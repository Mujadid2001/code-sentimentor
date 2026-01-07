from django.test import TestCase
from .models import CodeSnippet
from .analysis import analyze_code

class CodeSnippetModelTest(TestCase):
    def test_create_snippet(self):
        code = "print('hello')"
        snippet = CodeSnippet.objects.create(code=code)
        self.assertEqual(snippet.code, code)
        self.assertIsNotNone(snippet.created_at)

class AnalysisTest(TestCase):
    def test_analyze_code(self):
        code = "def func():\n    x = 1 + 2\n    return x"
        result = analyze_code(code)
        self.assertEqual(len(result), 3)
        self.assertIn('anxious', result[0])
        self.assertIn('aggressive', result[0])
        self.assertIn('lazy', result[0])