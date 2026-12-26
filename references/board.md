# Offline reference board

Build a local, self-contained HTML board from selected stills, contact sheets and precise source links. Use the user’s preferred deck or board format when specified. This renderer needs Python 3 and no installed packages. It embeds the selected files, including their metadata. Use only material suitable for the intended audience. Never publish the board by default.

Create a trusted JSON file alongside the project. Each beat includes one or more sources, the new shot and a test. The sample below describes the format. Replace the illustrative material with verified inputs.

```json
{
  "title": "The last lesson",
  "take": "The instructor reaches for the brake and, for the first time, lets the driver handle it.",
  "status": "Internal study · Rehearsal photos · Timing untested",
  "beats": [
    {
      "beat": "08–11 s · The hesitation",
      "question": "Can a foot show trust?",
      "refs": [
        {
          "source": "Passenger footwell rehearsal",
          "locator": "Camera B · take 3 · frames 24 and 46",
          "image": "stills/hover.jpg",
          "compare": "stills/rest.jpg",
          "seen": "The heel stays planted as the toe drops away from the second pedal.",
          "take": "Keep the heel as a pivot. Lose the red shoe that draws attention too early."
        }
      ],
      "shot": "Stay low and hold the pedal in frame until the shoe settles on the mat.",
      "test": "Vary the final hold. Reject a cut that makes the instructor appear to brake."
    }
  ]
}
```

- Supply one local `image` (JPEG, PNG, GIF or WebP), a direct HTTP(S) `url`, or both. Paths resolve from the JSON file. Use `url` alone for inspected references kept at source. Remote media are never fetched. Use `strip: true` for a wide sequence to allow horizontal inspection on small screens.
- Optional `compare` adds a second local image to toggle against the first. Match shape and size for a meaningful cut. Identify both in presentation order. To avoid a false impression of motion, label still comparisons clearly.
- Keep source labels and locators readable without the notes. Specify local IDs or collection paths when no link is available. If embedding would be inappropriate, use a link instead. Keep uninspected leads outside the board.
- Optional top-level `next` gives the highest priority test or decision. Keep results and pending tests distinct.

Run from the skill folder, with paths to your manifest and a new output file.

```sh
python3 scripts/board.py /path/to/board.json /path/to/board.html
```

Open the file, check every image and flip, then hide notes and read the images in order. Check the narrowest intended screen. Source links require connectivity. Keep the editable JSON with its assets. The HTML travels alone.
