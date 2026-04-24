# test_question.py
import pytest
from question import Question

class TestQuestion:
    
    def test_exact_match(self):
        q = Question("Яблоко", "яблоко")
        assert q.check_answer("яблоко") is True

    def test_case_insensitive(self):
        q = Question("Яблоко", "яблоко")
        assert q.check_answer("ЯБЛОКО") is True

    def test_strip_whitespace(self):
        q = Question("Яблоко", "яблоко")
        assert q.check_answer("  яблоко  ") is True

    def test_wrong_answer(self):
        q = Question("Яблоко", "яблоко")
        assert q.check_answer("груша") is False

    def test_empty_strings(self):
        q = Question("", "")
        assert q.check_answer("") is True