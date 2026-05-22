from django.test import TestCase
from .models import Category, Recipe


class CategoryModelTest(TestCase):
    """Tests for the Category model."""

    def setUp(self):
        self.category = Category.objects.create(name="Desserts")

    def test_category_creation(self):
        """Test that a Category instance is created correctly."""
        self.assertIsInstance(self.category, Category)
        self.assertEqual(self.category.name, "Desserts")

    def test_category_str(self):
        """Test the string representation of Category."""
        self.assertEqual(str(self.category), "Desserts")

    def test_category_name_field(self):
        """Test that the name field is a CharField."""
        field = Category._meta.get_field("name")
        self.assertEqual(field.get_internal_type(), "CharField")

    def test_category_iter(self):
        """Test that __iter__ returns field name/value pairs."""
        fields = dict(self.category)
        self.assertIn("name", fields)
        self.assertEqual(fields["name"], "Desserts")

    def test_category_iter_contains_id(self):
        """Test that __iter__ includes the id field."""
        fields = dict(self.category)
        self.assertIn("id", fields)
        self.assertEqual(fields["id"], self.category.id)

    def test_category_verbose_name(self):
        """Test the verbose name of Category model."""
        self.assertEqual(Category._meta.verbose_name, "Category")

    def test_category_verbose_name_plural(self):
        """Test the plural verbose name of Category model."""
        self.assertEqual(Category._meta.verbose_name_plural, "Categories")
