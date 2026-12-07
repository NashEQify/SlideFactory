# SlideFactory

SlideFactory is a skill for coding agents such as Claude Code and Codex.
The agent turns your content into a presentation in a single offline HTML file.
You open it in your browser, edit it directly, present it and save it.
To continue, you hand the agent the latest saved HTML.

[![CI](https://github.com/NashEQify/SlideFactory/actions/workflows/ci.yml/badge.svg?event=pull_request)](https://github.com/NashEQify/SlideFactory/actions/workflows/ci.yml)

## Try it now

Open a starter file from your clone directly in your browser (GitHub only shows the source):

- [Consulting](skills/slidefactory/assets/consulting.html): clean surfaces, sans-serif type.
- [Editorial](skills/slidefactory/assets/editorial.html): its own layout, serif type.
- [Clean MBB](skills/slidefactory/assets/mbb.html): dark consulting look with action titles.
- Without sample content: [Consulting blank](skills/slidefactory/assets/consulting-blank.html), [Editorial blank](skills/slidefactory/assets/editorial-blank.html), [Clean MBB blank](skills/slidefactory/assets/mbb-blank.html).

What the embedded editor (version 2.0.0, English interface) can do:

- Edit text in place; move and resize objects.
- Insert, replace and crop images; insert shapes, text boxes and slides.
- Set font, font size, colors and highlighting, and copy formatting.
- Reorder, hide and delete slides; slide links with a way back (B key), for example to backup slides.
- Deep dives: double-clicking a marked area or following a slide link opens the detail slide as an overlay; B closes it.
- Comments and post-its per slide as guidance for the agent.
- Speaker notes right below the slide.
- Fullscreen (F, keeps edit mode) and a presenter view with notes, next slide and schedule; in fullscreen the
  current slide's background fills the margins, even on screens that are not 16:9.
- Print/PDF: slides, slides with notes, or notes only.
- Dark and light color schemes, independent of the layout.
- Undo/Redo for every change.
- `Save HTML` → *Working copy with notes*: the file to keep working from.
- `Save HTML` → *Shared copy without notes*: a copy without speaker notes, comments and post-its.
- Runs offline, without a server or an app.
- Every starter file opens with overview slides on type sizes, colors and components.

## Set it up as a skill

In the root folder of your clone, for Claude Code:

```bash
mkdir -p ~/.claude/skills && ln -s "$PWD/skills/slidefactory" ~/.claude/skills/slidefactory
```

For Codex and other agents that read `~/.agents/skills`:

```bash
mkdir -p ~/.agents/skills && ln -s "$PWD/skills/slidefactory" ~/.agents/skills/slidefactory
```

Invoke it in the chat with `/slidefactory` (Claude Code) or `$slidefactory` (Codex). For example:

> /slidefactory Use `<repo>/skills/slidefactory/assets/consulting.html` as the template.
> Create `presentation.html` here for [goal, audience, content].

You choose the design through the path of the starter file; `<repo>` is your clone.

What you can ask the agent to do:

- Create a new deck from a design.
- Change an existing deck later: name the latest saved HTML.
  Identifiers and your direct edits are preserved.
- Update the editor in an older deck.
- Switch colors without changing the layout.
- Add your own diagrams and slide layouts.

The agent follows the instructions in the [skill](skills/slidefactory/SKILL.md).
You don't need to run any Python or shell commands yourself.

## Developing the package

`src/editor/` is the editor, `src/designs/` holds the designs and color roles, and `src/templates/` the layout examples.

```bash
npm ci
npm run build
pip install -r requirements-dev.txt
python3 -m playwright install chromium
python3 -m pytest -q -n auto
```

[CI](.github/workflows/ci.yml) checks that the starter files match a build from `src/` and runs all tests.
`SF_BROWSER=firefox` or `SF_BROWSER=webkit` selects a different test browser.

Real presentations, images and screenshots do not belong in this repository.
After changes in `src/`, run `npm run format` and `npm run build` and commit the
generated files under `skills/slidefactory/assets/` as well.

## License

[Apache-2.0](LICENSE), copyright git@griessing.com, see [NOTICE](NOTICE). Every presentation carries
the notice: as a header in the editor code and the editor styles, as `generator` and `copyright` entries in the head
of the file, and as a link to this repository on the "SlideFactory" wordmark in the toolbar. These notices must be
preserved when you redistribute the files (Apache-2.0, section 4).
