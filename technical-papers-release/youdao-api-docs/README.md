# Youdao Translation API — Independent Documentation Redesign

A Chinese-first, static documentation site that reorganizes the public Youdao Zhiyun Text Translation API and Document Translation API into a developer-oriented information architecture.

> This is an independent portfolio project. It is not an official Youdao website, SDK, or endorsed documentation. API details are summarized from public official documentation. Verify all specifications against the current official docs and your account's console configuration before production use.

## Preview locally

1. Unzip the package.
2. Open `index.html` in a modern browser.
3. The site uses local CSS and JavaScript only; no build step or third-party dependency is required.

For best behavior with clipboard features, you can serve the folder locally:

```bash
python -m http.server 8000
```

Then open `http://localhost:8000`.

## Deploy as a static site

You can publish the folder with GitHub Pages, Cloudflare Pages, Netlify, or another static host. Upload the contents of this directory as the site root. No API keys are required to display the documentation.

## Project structure

```text
youdao-api-docs-redesign/
├── index.html
├── styles.css
├── app.js
├── README.md
├── SOURCES.md
└── openapi/
    └── youdao-translation-apis.yaml
```

## Security

- Never put `appSecret` in browser code, a public repository, or a mobile app bundle.
- Generate signatures and call authenticated endpoints from a trusted backend.
- The examples use environment variables and placeholders; they have not been live-tested with a real Youdao account.

## Editorial scope

Included: text translation, document upload, task status query, document download, v3 signing, selected language codes, task states, common errors, and editorial audit notes.

Not included: account creation walkthrough screenshots, pricing guarantees, live API calls, a complete mirror of every language/error code, or any non-public product information.

## Runnable Python examples

Install the dependency:

```bash
python -m pip install requests
```

Set `YOUDAO_APP_KEY` and `YOUDAO_APP_SECRET` in your server environment, then run scripts from the `examples/` directory. The examples are reference implementations and have not been live-tested with a real account. Confirm your account's enabled file formats and language pairs first.

```bash
cd examples
python text_translation.py
```

For document translation, edit the file path and language pair in `document_translation.py`. The workflow is upload → query until status `4` → download.

## v1.1 local verification and publishing

Run `python -m unittest -v` from `examples/` after installing `requirements.txt`. The full document workflow is now `python document_translation.py sample.pdf translated.docx --source en --target zh-CHS`. A bounded polling policy, conservative encoded size check and exclusive output creation are client-side choices. No live API calls are made in unit tests.
