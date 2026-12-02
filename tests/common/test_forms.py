from django.test import SimpleTestCase

from common.forms import SearchForm


class CommonFormTests(SimpleTestCase):
    def test_search_form_accepts_a_short_query(self):
        self.assertTrue(SearchForm(data={"query": "python"}).is_valid())

    def test_search_form_rejects_a_query_over_100_characters(self):
        form = SearchForm(data={"query": "x" * 101})
        self.assertFalse(form.is_valid())
        self.assertIn("query", form.errors)
