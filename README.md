# Stack & Heap

A website where students learn C and C++ from their first program through advanced topics and down to how the languages work underneath.

## Run it on your computer

```sh
npm install
npm run dev
```

Then open the address it prints (it ends in `/stack-and-heap/`).

## How it's organised

- `src/data/curriculum.js`: the whole course map. Four tracks (Foundations, C, C++, Core) and their modules.
- `src/pages/lessons/*.mdx`: one file per lesson, written in Markdown. The frontmatter at the top sets the title, track and module.
- `src/layouts/`: the page frame and the lesson frame.
- `public/widgets.js`: the interactive parts: build pipeline explorer, step-through memory diagrams, memory map, quizzes, progress and copy buttons. Their content (steps, quiz questions) lives at the top of each section in this file.
- `public/styles.css`: all the styling.

## Adding a lesson

1. Write `src/pages/lessons/<slug>.mdx`, copying the frontmatter from an existing lesson.
2. In `src/data/curriculum.js`, put `'<slug>'` in that module's sixth field so the course map links to it.
3. For a quiz, add questions under `QUIZ` in `public/widgets.js` and drop `<div class="quiz" data-q="your-id"></div>` into the lesson.

## Publishing

Every push to `main` builds the site and publishes it with GitHub Pages (see `.github/workflows/deploy.yml`). In the repository's Settings > Pages, set Source to "GitHub Actions" once.

If the repository isn't called `stack-and-heap`, change `base` in `astro.config.mjs` to match.
