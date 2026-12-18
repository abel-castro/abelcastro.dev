# abelcastro.dev

Source code of [abelcastro.dev](https://abelcastro.dev).

Built with Django and created with [DDST](https://github.com/abel-castro/ddst).

My goal was to create a simple solution for blogging without using a CMS.
This blog only uses django core functionalities and the great Markdown editor
[martor](https://github.com/agusmakmun/django-markdown-editor).

## API

This project provides a REST-API for accessing the blog and sports-dashboard data.
See the documentation here: https://abelcastro.dev/api/docs/ (swagger-ui) or https://abelcastro.dev/api/docs/redoc/ (redoc)


## Graphql

A graphql api that also provides blog and sports-dashboard data is also available. See `/grapqhl` for more details.

## Export published posts to Astro

After deploying the command, run this from the project directory on the VPS.
It writes one Markdown file directly on the host.

```sh
docker compose -f docker-compose.prod.yml exec -T django python manage.py export_posts > posts.md
```

Each post starts with `<!-- post: slug -->`, followed by Astro frontmatter
and the original Markdown. Empty descriptions fall back to the title.
Media links are preserved. Copy any locally hosted media separately.

Download `posts.md` to the root of [the Astro project](https://github.com/abel-castro/abelcastro.dev-astro).
Astro expects one file per post. Run this once to split the export without
overwriting existing Markdown files, then check the build.

```sh
node --input-type=module <<'JS'
import { readFileSync, writeFileSync } from 'node:fs';
const posts = readFileSync('posts.md', 'utf8').split(/(?:^|\n\n)<!-- post: ([\w-]+) -->\n(?=---\n)/);
for (let i = 1; i < posts.length; i += 2) {
    writeFileSync(`src/content/blog/${posts[i]}.md`, posts[i + 1], { flag: 'wx' });
}
JS
pnpm build
```

## Development

- Create a .env file from the template env_template_dev with the desired values.

- Build the development image: `docker-compose build `

- Run `docker-compose up` and go to http://0.0.0.0:8000
  to see your runserver.

## Other commands

- Pytest

```
docker-compose run --rm django pytest
```

- Run black

```
docker-compose run --rm django black .
```

- Manual get data from API-Football standings

```
docker-compose run --rm django /app/manage.py import_league_standings
```

## Credits

- https://github.com/testdrivenio/django-on-docker-letsencrypt (staging setup
  is not working)
- [Bootstrap 5 Cover Example](https://getbootstrap.com/docs/5.0/examples/cover/)
