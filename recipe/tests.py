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


class RecipeModelTest(TestCase):
    """Tests for the Recipe model."""

    def setUp(self):
        self.category = Category.objects.create(name="Main Course")
        self.recipe = Recipe.objects.create(
            title="Pasta Carbonara",
            description="A classic Italian pasta dish.",
            instructions="Cook pasta, mix with eggs and cheese.",
            ingredients="Pasta, eggs, cheese, bacon",
            category=self.category,
        )

    def test_recipe_creation(self):
        """Test that a Recipe instance is created correctly."""
        self.assertIsInstance(self.recipe, Recipe)
        self.assertEqual(self.recipe.title, "Pasta Carbonara")

    def test_recipe_str(self):
        """Test the string representation of Recipe."""
        self.assertEqual(str(self.recipe), "Pasta Carbonara")

    def test_recipe_title_field(self):
        """Test that the title field is a CharField."""
        field = Recipe._meta.get_field("title")
        self.assertEqual(field.get_internal_type(), "CharField")

    def test_recipe_description_field(self):
        """Test that the description field is a TextField."""
        field = Recipe._meta.get_field("description")
        self.assertEqual(field.get_internal_type(), "TextField")

    def test_recipe_instructions_field(self):
        """Test that the instructions field is a TextField."""
        field = Recipe._meta.get_field("instructions")
        self.assertEqual(field.get_internal_type(), "TextField")

    def test_recipe_ingredients_field(self):
        """Test that the ingredients field is a TextField."""
        field = Recipe._meta.get_field("ingredients")
        self.assertEqual(field.get_internal_type(), "TextField")

    def test_recipe_created_at_auto_set(self):
        """Test that created_at is set automatically on creation."""
        self.assertIsNotNone(self.recipe.created_at)

    def test_recipe_updated_at_auto_set(self):
        """Test that updated_at is set automatically on save."""
        self.assertIsNotNone(self.recipe.updated_at)

    def test_recipe_category_relation(self):
        """Test that Recipe has a ForeignKey to Category."""
        self.assertEqual(self.recipe.category, self.category)
        self.assertEqual(self.recipe.category.name, "Main Course")

    def test_recipe_category_related_name(self):
        """Test that Category can access its recipes via related_name."""
        recipes = self.category.recipes.all()
        self.assertIn(self.recipe, recipes)

    def test_recipe_verbose_name(self):
        """Test the verbose name of Recipe model."""
        self.assertEqual(Recipe._meta.verbose_name, "Recipe")

    def test_recipe_verbose_name_plural(self):
        """Test the plural verbose name of Recipe model."""
        self.assertEqual(Recipe._meta.verbose_name_plural, "Recipes")

    def test_recipe_cascade_delete(self):
        """Test that recipes are deleted when category is deleted."""
        recipe_id = self.recipe.id
        self.category.delete()
        self.assertFalse(Recipe.objects.filter(id=recipe_id).exists())

    def test_multiple_recipes_per_category(self):
        """Test that multiple recipes can belong to the same category."""
        recipe2 = Recipe.objects.create(
            title="Spaghetti Bolognese",
            description="Another Italian classic.",
            instructions="Cook meat sauce, serve over spaghetti.",
            ingredients="Spaghetti, beef, tomatoes, onion",
            category=self.category,
        )
        self.assertEqual(self.category.recipes.count(), 2)
        recipe2.delete()
