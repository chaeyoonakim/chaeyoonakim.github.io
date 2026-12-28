# chaeyoonakim.github.io

Personal site of Chaeyoon Kim, a London-based Data Scientist and Certified AI Ethicist:
summary, projects, CV and writing on data science, responsible AI
and health data.

Live at **https://chaeyoonakim.github.io**

## Structure

```
index.html               # landing page at /
home/
  index.html             # the same landing page at /home
writing.html             # writing index at /writing
cv/
  index.html             # CV page at /cv
projects/
  index.html             # project cards at /projects
_about/
  *.md                   # one homepage section each, after 01 Summary
_projects/               # one Markdown file per project card (front matter only)
_posts/                  # writing: on-site posts and redirect stubs
_includes/
  home.html              # landing page content: hero, 01 Summary, About sections
  project-card.html      # project card partial (Jekyll requires _includes at the root)
_layouts/
  default.html           # page shell: all CSS, navigation, footer
  post.html              # a single writing entry: renders content or redirects
assets/img/              # thumbnails and post images
.github/workflows/ci.yml # build and content checks
_config.yml              # site metadata, collections, plugins, analytics token
Gemfile                  # github-pages gem, for local preview
.gitattributes           # keeps PDF and PNG files binary
```

## Pages

| Route | Source | Content |
|-------|--------|---------|
| `/home` and `/` | `_includes/home.html` | Hero with links, Summary (`#summary`), one section per `_about/` entry |
| `/projects` | `projects/index.html` | Project cards from `_projects/`, in two columns plus "More projects" |
| `/cv` | `cv/index.html` | Experience, projects, education, certifications, community |
| `/writing` | `writing.html` | All writing, in three sections |
| `/:year/:month/:day/:title/` | `_posts/*.md` | One writing entry |
| `/feed.xml` | `jekyll-feed` | Atom feed of posts |

## Editing the site

| To change | Edit |
|-----------|------|
| Name, tagline, hero buttons, skill tags | `_includes/home.html` (top section) |
| Summary heading, text, community roles, key facts | `_includes/home.html` (`#summary`) |
| About sections | `_about/` (see [About](#about)) |
| Navigation, footer, styling | `_layouts/default.html` |
| Projects | `_projects/` (cards), `projects/index.html` (page and column titles) |
| Writing | `_posts/` |
| CV | `cv/index.html` |

## About

Each file in `_about/` is one section on the homepage, numbered automatically from 02. The personal statement is a post in `_posts/`.

```yaml
---
title: "Volunteering"
order: 3                    # position on the page, lowest first
label: "As of May 2027"     # optional; small label above the section, defaults to the title
heading: "Large heading"    # optional
anchor: volunteering        # optional; link target, defaults to the file name
published: false            # optional; hides the section while drafting
---
Markdown text.
```

`###` headings become the small accent labels between paragraphs.

## Projects

Add a file to `_projects/`. It appears on `/projects` with no other change.

```yaml
---
title: "Project title"
period: "May 2026"                # shown on the card; use 'period', not 'date'
context: "Hackathon · NHS"        # optional, shown after the period
github: "https://github.com/chaeyoonakim/your-repo"   # public repositories only; omit if private
app_url: "https://your-app.example.com/"              # optional live app
links:                                                # optional extra links
  - label: "Paper"
    url: "https://example.com/paper.pdf"
badge: "In Progress"              # optional; "In Progress" is green
thumb: "/assets/img/your-thumb.png"                   # optional
thumb_alt: "Describe the image"
excerpt: "One paragraph shown on the card."
group: left                       # left, right or more
order: 4                          # position within the group, lowest first
---
```

| `group` | Where it appears |
|---------|------------------|
| `left` | "NLP, Text & QA" column |
| `right` | "AI Engineering & ML" column |
| `more` | "More projects" grid, shown without thumbnails |

- The card opens `app_url` if set, otherwise `github`, otherwise the first of `links`. With `app_url` it also shows "Live app" and "Repository" links.
- Thumbnails are shown cropped to fit. 840×360 works well.

## Writing

Add `_posts/YYYY-MM-DD-your-title.md`. The `type` field decides the section on `/writing`.

| `type` | Section | Use for |
|--------|---------|---------|
| `project` | Project notes | Data science and project write-ups |
| `reflection` | Reflections | Personal pieces and writing in Korean |
| `linkedin` | Talks & articles | Articles on LinkedIn |
| `external` | Talks & articles | Anything else published elsewhere |

**On-site post** (`type: project` or `type: reflection`):

```yaml
---
layout: post
type: project
title: "Post title"
date: 2026-05-25
summary: "One line shown on the card and above the post."   # optional
tags: [python, nlp]                                        # optional
---
```

**Link to something published elsewhere** (`type: linkedin` or `type: external`):

```yaml
---
layout: post
type: linkedin
title: "Article title"
date: 2026-04-28
source: "LinkedIn"                                         # optional, shown after the date on the card
redirect_to: https://www.linkedin.com/pulse/...
redirect_note: "This poster was presented at a conference."  # optional
redirect_label: "View poster ↗"                              # optional
---
```

The page redirects straight to `redirect_to`. Without `redirect_note` and `redirect_label`
it describes a LinkedIn article.

## CV

`cv/index.html` is the only public CV, at `/cv`.

A PDF version and its script (`cv/build_cv.py`) are kept on the author's machine only. Both
are listed in `.gitignore`, so they are not committed or published, and the PDF may differ
from the web page. Because Git does not track them, keep your own backup.

## Preview, checks and deployment

Preview locally (Ruby 3.3):

```bash
bundle install
bundle exec jekyll serve
```

**CI** runs on pull requests to `main` and on pushes to `main`. It builds the site with
`actions/jekyll-build-pages`, the same builder GitHub Pages uses, and checks that:

- the landing page exists at `/` and `/home`, and the personal statement post is rendered
- `/cv` and `/projects` exist, and `/projects` lists the cards
- the PDF CV and its script have not been committed
- every project `thumb` resolves

**Deployment:** GitHub Pages publishes from the root of `main` after each merge.

## License

Code in this repository is released under the [MIT License](LICENSE).

All written content (blog posts, CV, project descriptions and other prose)
is © 2026 Chaeyoon Kim, all rights reserved, and is not covered by the MIT
license.
