from datetime import date
from io import StringIO

from django.core.management import call_command
from pytest import mark

from .models import Post, Tag


@mark.django_db
def test_export_posts():
    post = Post.objects.create(
        title='Django: "Café" #1',
        slug="django-cafe",
        meta_description="First line\nSecond line",
        content="## Hello\n\n---\n\n```python\nprint('☕')\n```",
        date=date(2025, 6, 1),
        published=True,
    )
    post.tags.add(Tag.objects.create(name="Python"), Tag.objects.create(name="Django"))
    Post.objects.create(
        title="No tags", slug="no-tags", date=date(2025, 5, 1), published=True
    )
    Post.objects.create(title="Draft", slug="draft", date=date(2025, 6, 2))
    output = StringIO()

    call_command("export_posts", stdout=output)

    assert output.getvalue() == (
        "<!-- post: django-cafe -->\n"
        "---\n"
        'title: "Django: \\"Café\\" #1"\n'
        'date: "2025-06-01"\n'
        'description: "First line\\nSecond line"\n'
        'tags: ["python", "django"]\n'
        "draft: false\n"
        "---\n\n"
        f"{post.content}\n\n"
        "<!-- post: no-tags -->\n"
        "---\n"
        'title: "No tags"\n'
        'date: "2025-05-01"\n'
        'description: "No tags"\n'
        "tags: []\n"
        "draft: false\n"
        "---\n\n"
    )


@mark.django_db
def test__no_n_plus_one(client, django_assert_max_num_queries):
    """
    Ensure that n+1 does not affect the blog index page.
    """
    tag_1 = Tag.objects.create(name="Tag 1")

    post_1, created = Post.objects.get_or_create(
        title="title 1",
        slug="slug-1",
        meta_description="post 1",
        content="post 1",
        published=True,
    )
    post_1.tags.add(tag_1)

    with django_assert_max_num_queries(5):
        response = client.get("/")
        assert response.status_code == 200

    tag_2 = Tag.objects.create(name="Tag 2")
    post_2, created = Post.objects.get_or_create(
        title="title 2",
        slug="slug-2",
        meta_description="post 2",
        content="post 2",
        published=True,
    )
    post_2.tags.add(tag_2)

    with django_assert_max_num_queries(5):
        response = client.get("/")
        assert response.status_code == 200
