import json

from blog.models import Post
from django.core.management.base import BaseCommand


def as_markdown(post):
    metadata = {
        "title": post.title,
        "date": post.date.isoformat(),
        "description": post.meta_description or post.title,
        "tags": [tag.name for tag in post.tags.all()],
        "draft": False,
    }
    # JSON values are valid YAML and safely quote multiline text and punctuation.
    frontmatter = "\n".join(
        f"{key}: {json.dumps(value, ensure_ascii=False)}"
        for key, value in metadata.items()
    )
    return f"<!-- post: {post.slug} -->\n---\n{frontmatter}\n---\n\n{post.content}"


class Command(BaseCommand):
    help = "Write all published posts as Markdown to stdout."

    def handle(self, *args, **options):
        posts = Post.objects.filter(published=True).prefetch_related("tags")
        self.stdout.write("\n\n".join(as_markdown(post) for post in posts), ending="")
