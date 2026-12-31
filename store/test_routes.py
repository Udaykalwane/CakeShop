from django.test import TestCase, override_settings


class PublicPageSmokeTests(TestCase):
    def test_public_pages_do_not_raise_template_not_found(self):
        paths = [
            "/about/",
            "/contact/",
            "/faq/",
            "/terms/",
            "/privacy/",
            "/shipping/",
            "/returns/",
            "/blog/",
            "/blog/sample-post/",
            "/offers/",
            "/offers/sample-offer/",
            "/testimonials/",
            "/profile/",
            "/profile/edit/",
            "/profile/addresses/",
            "/profile/address/add/",
            "/profile/address/edit/1/",
            "/robots.txt/",
        ]
        for path in paths:
            with self.subTest(path=path):
                response = self.client.get(path)
                self.assertEqual(response.status_code, 200)

    @override_settings(DEBUG=False)
    def test_unknown_page_returns_real_404_status(self):
        response = self.client.get("/this-page-does-not-exist/")
        self.assertEqual(response.status_code, 404)
