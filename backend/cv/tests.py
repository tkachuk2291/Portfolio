from django.core.management import call_command
from django.urls import reverse
from rest_framework.test import APITestCase

from .models import Product, Profile


class ProfileApiTests(APITestCase):
    @classmethod
    def setUpTestData(cls):
        call_command("loaddata", "initial", verbosity=0)

    def test_profile_returns_full_page_payload(self):
        response = self.client.get(reverse("profile"))
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["name"], "Anton Tkachuk")
        for key in ["metrics", "experience", "products", "principles"]:
            self.assertTrue(data[key], key)

    def test_about_is_split_into_paragraphs(self):
        data = self.client.get(reverse("profile")).json()
        self.assertGreater(len(data["about"]), 1)
        self.assertTrue(all("\n\n" not in p for p in data["about"]))

    def test_lists_are_split(self):
        data = self.client.get(reverse("profile")).json()
        job = data["experience"][0]
        self.assertIsInstance(job["highlights"], list)
        self.assertIn("Django", job["tech"])

    def test_product_links_are_built_from_profile(self):
        product = Product.objects.exclude(repo="").exclude(bot_username="").first()
        data = self.client.get(reverse("product-detail", args=[product.pk])).json()
        self.assertEqual(data["bot_url"], f"https://t.me/{product.bot_username}")
        self.assertTrue(data["repo_url"].endswith(f"/{product.repo}"))

    def test_ordering_follows_order_field(self):
        names = [p["name"] for p in self.client.get(reverse("product-list")).json()]
        expected = list(Product.objects.order_by("order", "id").values_list("name", flat=True))
        self.assertEqual(names, expected)

    def test_api_is_read_only(self):
        self.assertEqual(self.client.post(reverse("product-list"), {}).status_code, 405)
        self.assertEqual(self.client.put(reverse("profile"), {}).status_code, 405)

    def test_missing_profile_is_404(self):
        Profile.objects.all().delete()
        self.assertEqual(self.client.get(reverse("profile")).status_code, 404)

    def test_schema_is_generated(self):
        response = self.client.get(reverse("schema"))
        self.assertEqual(response.status_code, 200)
        self.assertIn(b"/api/profile/", response.content)
