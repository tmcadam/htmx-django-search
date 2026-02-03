from django.test import TestCase
from django.urls import reverse
from .models import YourModel  # Replace with your actual model

class SearchViewTests(TestCase):
    def setUp(self):
        YourModel.objects.create(name="Test Item 1")
        YourModel.objects.create(name="Test Item 2")
        YourModel.objects.create(name="Another Item")

    def test_search_results(self):
        response = self.client.get(reverse('search_view_name'), {'query': 'Test'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Item 1")
        self.assertContains(response, "Test Item 2")
        self.assertNotContains(response, "Another Item")

    def test_empty_search_results(self):
        response = self.client.get(reverse('search_view_name'), {'query': 'Nonexistent'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "No results found")  # Adjust based on your template's message

    def test_search_with_partial_match(self):
        response = self.client.get(reverse('search_view_name'), {'query': 'Item'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, "Test Item 1")
        self.assertContains(response, "Test Item 2")
        self.assertContains(response, "Another Item")