from rest_framework import serializers
from .models import HomePage
from recipes.utils.images import image_payload


class HomeSerializer(serializers.ModelSerializer):
    hero_image = serializers.SerializerMethodField()
    hero_cta = serializers.SerializerMethodField()
    value_bar = serializers.SerializerMethodField()
    how_it_works_list = serializers.SerializerMethodField()
    how_it_works_cta = serializers.SerializerMethodField()
    about_cta = serializers.SerializerMethodField()
    categories = serializers.SerializerMethodField()
    meta = serializers.SerializerMethodField()
    og_image = serializers.SerializerMethodField()


    class Meta:
        model = HomePage
        fields = [
            "hero_title",
            "hero_image",
            "hero_subtitle",
            "hero_cta",
            "value_bar",
            "categories",
            "how_it_works_title",
            "how_it_works_text",
            "how_it_works_list",
            "how_it_works_cta",
            "about_title",
            "about_content",
            "about_cta",
            "email_signup_title",
            "email_signup_button_text",
            "email_signup_content",
            "meta",
            "og_image",
        ]

    def get_hero_image(self, obj):
        return image_payload(self.context["request"], obj.hero_image)
    
    def get_categories(self, obj):
        return obj.get_schema_categories()
    
    def get_hero_cta(self, obj):
        return obj.get_schema_hero_cta()
    
    def get_how_it_works_cta(self, obj):
        return obj.get_schema_how_it_works_cta()

    def get_about_cta(self, obj):
        return obj.get_schema_about_cta()
    
    def get_how_it_works_list(self, obj):
        return obj.get_schema_how_it_works_list()

    def get_value_bar(self, obj):
        return obj.get_schema_value_bar()
    
    def get_categories(self, obj):
        return obj.get_schema_categories()

    def get_meta(self, obj):
        return {
            'seo_title': obj.seo_title or obj.title,
            'search_description': obj.search_description,
            'slug': obj.slug,
            'first_published_at': obj.first_published_at,
            'last_published_at': obj.last_published_at,
        }
    
    def get_og_image(self, obj):
        request = self.context["request"]
        return request.build_absolute_uri(obj.hero_image.get_rendition("fill-1200x630|format-jpeg").url) if obj.hero_image else None
