from django.test import TestCase
from django.urls import reverse
from myapp.models import Contact


class ContactEditTests(TestCase):
    def setUp(self):
        self.contact = Contact.objects.create(
            name='Old Name',
            email='old@example.com',
            subject='Old subject',
            message='Old message',
        )

    def test_edit_page_displays_current_contact_details(self):
        response = self.client.get(reverse('edit', args=[self.contact.id]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, f'action="{reverse("edit", args=[self.contact.id])}"')
        self.assertContains(response, 'value="Old Name"')
        self.assertContains(response, 'value="old@example.com"')
        self.assertContains(response, 'value="Old subject"')
        self.assertContains(response, 'Old message</textarea>')

    def test_show_page_renders_contact_list(self):
        response = self.client.get(reverse('show'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'All Contacts')
        self.assertContains(response, self.contact.email)
        self.assertContains(response, f'href="{reverse("edit", args=[self.contact.id])}"')

    def test_edit_submission_updates_contact(self):
        response = self.client.post(
            reverse('edit', args=[self.contact.id]),
            {
                'name': 'New Name',
                'email': 'new@example.com',
                'subject': 'New subject',
                'message': 'New message',
            },
        )

        self.assertRedirects(response, reverse('show'))
        self.contact.refresh_from_db()
        self.assertEqual(self.contact.name, 'New Name')
        self.assertEqual(self.contact.email, 'new@example.com')
        self.assertEqual(self.contact.subject, 'New subject')
        self.assertEqual(self.contact.message, 'New message')
