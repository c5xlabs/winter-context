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

| Form                     | What the reader gets                                                  | Choose it when                                         |
| ------------------------ | --------------------------------------------------------------------- | ------------------------------------------------------ |
| Embedded video           | A player with controls, still until they press play                   | By default                                             |
| Preview linking to video | A moving GIF or animated PNG; a click opens the video with its player | A few seconds of motion show what the product is about |

The video is an H.264 MP4 attached to a comment in a public repository, since an attachment in a private one stays
private. Drop it into the comment box, or use `gh issue comment --attach`, which posts the comment; the README uses the
URL that produces. On a line of its own, that URL renders as the player, captioned with the file's name, so name the
file for what it shows. GitHub caps the video at 10 MB in a repository whose owner is on its free plan. An MP4 committed
to the repository or attached to a release does not play.

Put a preview's link inside a centered paragraph, as below. A Markdown image link that stands alone in its paragraph has
been seen to render as the video player instead of the preview, so check the rendered page. The line under the image
tells the reader there is a video to open.

```html
<p align="center">
  <a href="https://github.com/user-attachments/assets/<id>">
    <picture>
      <source media="(prefers-reduced-motion: reduce)" srcset="./docs/media/preview-still.png">
      <img src="./docs/media/preview.png" alt="Two agents fix a bug in separate environments. Opens the video." width="840">
    </picture>
    <br>▶ Watch the video
  </a>
</p>
```

An animated PNG keeps terminal text sharp, and needs the `<picture>` above to hold still for a reader who asks for
reduced motion. GitHub holds a GIF still for that reader, so a GIF is a plain `<img>` inside the link. Keep either to a
few megabytes, since every visitor downloads it.

## Accessibility (`wctx:readme-demo-accessible`)

The page says in words whatever the demo shows, because a video has no alt text on GitHub. A preview's alt text says
what happens in it and that it opens the video. A preview plays once, for at most five seconds, and rests on a frame
worth reading, so that nobody needs to pause it.
