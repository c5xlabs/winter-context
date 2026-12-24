# Demo openers

Some products are quicker to watch than to describe. Their README can open with a demo, so a visitor sees the product
working before reading a word about it.

## Opener (`wctx:readme-demo-opener`)

A demo opener is optional, and encouraged for a product with something to see: a dashboard, an editor plugin, agents at
work in a terminal. Rules, a library, a fixture, or a command that prints a line of text keep the plain title.

The opener takes the place of the plain title. The product's name comes first as a centered title without the ❄️, with
its logo above if it has one, then a centered tagline of a few words, the demo, and a line of links when there are more
demos. The lede follows.

```markdown
<h1 align="center">Winter Example</h1>

<p align="center">A workspace for examples</p>

https://github.com/user-attachments/assets/<id>

<p align="center">
  <b>More demos:</b>
  <a href="./docs/demos/first-run.md">First run</a> |
  <a href="./docs/demos/recovery.md">Recovery</a>
</p>
```

Each further demo has a page of its own at `docs/demos/<name>.md`: the video's URL on the first line, one blank line, a
title that says what happens in it, then the story in words. The docs site imports Winter Workspace's pages from its
pinned release and accepts only that form, so that repository keeps nothing else in `docs/demos/`.

## Media (`wctx:readme-demo-media`)

| Form                     | What the reader gets                                                  | Choose it when                                                                     |
| ------------------------ | --------------------------------------------------------------------- | ---------------------------------------------------------------------------------- |
| Embedded video           | A player with controls, still until they press play                   | By default                                                                         |
| Preview linking to video | A moving GIF or animated PNG; a click opens the video with its player | Motion on the page shows what the product is about: a few seconds of it, or a tour |

The video is an H.264 MP4 attached to a comment in a public repository, since an attachment in a private one stays
private. Drop it into the comment box, or use `gh issue comment --attach`, which posts the comment; the README uses the
URL that produces. On a line of its own, that URL renders as the player, captioned with the file's name, so name the
file for what it shows. GitHub caps the video at 10 MB in a repository whose owner is on its free plan. An MP4 committed
to the repository or attached to a release does not play.

Put a preview's link inside a centered paragraph, as below, with nothing in that link but the image. GitHub drops the
preview from a link that also holds text or a line break, and turns a Markdown image link that stands alone in its
paragraph into the video player. So the line that tells the reader there is a video to open is a second link. Check the
rendered page either way.

```html
<p align="center">
  <a href="https://github.com/user-attachments/assets/<video>"><img src="https://github.com/user-attachments/assets/<gif>" alt="Two agents fix a bug in separate environments. Opens the video." width="840"></a>
  <br><a href="https://github.com/user-attachments/assets/<video>">▶ Watch the video</a>
</p>
```

GitHub holds a GIF still for a reader who asks for reduced motion, so a GIF is a plain `<img>`. An animated PNG keeps
terminal text sharper, but needs a `<picture>` with a still frame for that reader, and a `<picture>` inside a link to a
video has not been seen to survive GitHub's rendering. Use a GIF unless the rendered page shows the PNG.

Every visitor downloads the preview, so keep a short one to a few megabytes and a tour under 10 MB. A tour is 1680 px
wide and runs at 12 frames a second.

## Accessibility (`wctx:readme-demo-accessible`)

The page says in words whatever the demo shows, because a video has no alt text on GitHub. A preview's alt text says
what happens in it and that it opens the video.

A preview takes one of two lengths:

- **A short one** plays once, for at most five seconds, and rests on a frame worth reading, so that nobody needs to
  pause it.
- **A tour** loops, and may run a minute or so when the product has several things to show. The page gives no control to
  pause it, so it always links to the video, which has one, and nothing in it is said only there.
