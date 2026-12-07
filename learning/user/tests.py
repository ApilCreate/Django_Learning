from django.test import TestCase
from .models import User, Profile


class ProfileTests(TestCase):
    def test_profile_str_is_username(self):
        user = User.objects.create(username="apil", email="a@example.com")
        profile = Profile.objects.create(user=user, bio="hi", contact="123")
        self.assertEqual(str(profile), "apil")
