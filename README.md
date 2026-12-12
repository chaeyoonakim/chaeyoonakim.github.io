# chaeyoonakim.github.io

Personal site of Chaeyoon Kim, a London-based Data Scientist and Certified AI Ethicist:
summary and personal statement, projects, CV and writing on data science, responsible AI
and health data.

Live at **https://chaeyoonakim.github.io**

## Structure

```
index.html               # homepage: hero, 01 Summary, 02 statement, 03 Projects
writing.html             # writing index at /writing
cv/
  index.html             # CV page at /cv
  build_cv.py            # builds the PDF CV (not published)
  Chaeyoon_Kim_CV.pdf    # downloadable CV
_about/
  personal-statement.md  # text of the homepage's 02 section
_projects/               # one Markdown file per project card (front matter only)
_posts/                  # writing: on-site posts and redirect stubs
_includes/
  project-card.html      # project card partial (Jekyll requires _includes at the root)
_layouts/
  default.html           # page shell: all CSS, navigation, footer
  post.html              # a single writing entry: renders content or redirects
assets/img/              # thumbnails and post images
.github/workflows/ci.yml # build and content checks
_config.yml              # site metadata, collections, plugins, analytics token
Gemfile                  # Jekyll 4.3 + jekyll-feed, used by CI
.gitattributes           # keeps PDF and PNG files binary
```

## Pages

| Route | Source | Content |
|-------|--------|---------|
| `/` | `index.html` | Hero with links, Summary (`#about`), statement (`#statement`), Projects (`#projects`) |
| `/cv` | `cv/index.html` | Experience, projects, education, certifications, community |
| `/writing` | `writing.html` | All writing, in two groups |
| `/:year/:month/:day/:title/` | `_posts/*.md` | One writing entry |
| `/feed.xml` | `jekyll-feed` | Atom feed of posts |

## Editing the site

| To change | Edit |
|-----------|------|
| Name, tagline, hero buttons, skill tags | `index.html` (top section) |
| Summary heading, text, community roles, key facts | `index.html` (`#about`) |
| Personal statement | `_about/personal-statement.md`, and the "As of" date in `index.html` |
| Navigation, footer, styling | `_layouts/default.html` |
| Projects | `_projects/` |
| Writing | `_posts/` |
| CV | `cv/index.html` and `cv/build_cv.py` |

In the statement, `###` headings become the small accent labels between paragraphs.

## Projects

Add a file to `_projects/`. No change to `index.html` is needed.

```yaml
---
title: "Project title"
period: "May 2026"                # shown on the card; use 'period', not 'date'
context: "Hackathon · NHS"        # optional, shown after the period
github: "https://github.com/chaeyoonakim/your-repo"   # must be a public repository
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

- The card opens `app_url` if set, otherwise `github`. With `app_url` it also shows "Live app" and "Repository" links.
- Thumbnails are shown cropped to fit. 840×360 works well.

## Writing

Add `_posts/YYYY-MM-DD-your-title.md`. The `type` field decides the group on `/writing`.

**On-site post** (`type: reflection`, listed under "Reflections & project notes"):

```yaml
---
layout: post
type: reflection
title: "Post title"
date: 2026-05-25
summary: "One line shown on the card and above the post."   # optional
tags: [python, nlp]                                        # optional
---
```

**Link to something published elsewhere** (any other `type`, listed under "Talks & articles"):

```yaml
---
layout: post
type: linkedin
title: "Article title"
date: 2026-04-28
redirect_to: https://www.linkedin.com/pulse/...
redirect_note: "This poster was presented at a conference."  # optional
redirect_label: "View poster ↗"                              # optional
---
```

The page redirects straight to `redirect_to`. Without `redirect_note` and `redirect_label`
it describes a LinkedIn article.

## CV

The CV has two sources, kept in step by hand:

- `cv/index.html`, the full version at `/cv`
- `cv/build_cv.py`, a condensed version that produces the PDF

The PDF includes contact details and is public, both on the site and in this repository.

After editing, rebuild the PDF from the repository root:

```bash
pip install reportlab
python cv/build_cv.py
```

## Preview, checks and deployment

Preview locally (Ruby 3.3):

```bash
bundle install
bundle exec jekyll serve
```

**CI** runs on pull requests to `main` and on pushes to `main`. It builds the site and checks that:

- the homepage exists and the statement is rendered
- `/cv` and the PDF exist, and `build_cv.py` is not published
- every project `thumb` resolves

**Deployment:** GitHub Pages publishes from the root of `main` after each merge.

> **Version difference:** Pages builds this branch with its own Jekyll 3.10, while CI and the
> local preview use Jekyll 4.3. A passing CI build does not prove the live build will look the
> same, so check the live site after merging.

## License

Code in this repository is released under the [MIT License](LICENSE).

All written content (blog posts, CV, project descriptions and other prose)
is © 2026 Chaeyoon Kim, all rights reserved, and is not covered by the MIT
license.
