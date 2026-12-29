# Commercial Visual References

Find visual references for a specific directing decision. Build a board from inspected shots and stills. Show what each reference contributes and how to test the idea in your own scene.

[Marketing Skills](https://marketingskills.net/skills/commercial-visual-references/) · [Install](#install) · [Try it](#try-it) · [Related skills](#related-skills) · [Licence](LICENSE)

## Install

```bash
npx skills add marketingskills/commercial-visual-references
```

## Try it

> Use $commercial-visual-references to plan a 15-second spot about a driving instructor learning to trust a pupil. Find three visual references for the moment the instructor lets go. Give a source, a precise observation and a rehearsal test for each.

## From reference to rehearsal

A useful reference answers a question about the proposed film. For example, how can the audience tell that the instructor trusts the pupil without a line of dialogue?

| Decision | What to look for | What to test |
|---|---|---|
| Show hesitation | A foot hovering above a second brake pedal | Keep the heel still and compare two timings for the release. |
| Show trust | An instructor looking out of the side window | Check whether the gesture reads as relaxation or distraction. |
| Choose the ending | The pupil handling a turn without help | Watch without sound and check when the change becomes clear. |

These are proposed shots. The [research guide](references/research.md) explains how to locate and verify references. The [director studies](references/directors.md) compare how filmmakers solved different problems.

## Make an offline reference board

Follow the [board guide](references/board.md) to create a JSON file with your selected images or links, source details and proposed shots. From the repository root, run the builder with Python 3 and a fresh output filename.

```bash
python3 scripts/board.py board.json board.html
```

Open the HTML file and hide the notes to check the sequence. The builder embeds local images. Use source links for material you want to keep at its original location. Keep the JSON and local images together for later edits.

## Related skills

- [Creative Multiverse](https://github.com/marketingskills/creative-multiverse) · Explore several ways to tell the same story.
- [AI Filmmaking](https://github.com/marketingskills/ai-filmmaking) · Test a film in Blender before committing to the final shots.
- [One-Take Filmmaking](https://github.com/marketingskills/one-take-filmmaking) · Stage a story in one continuous shot.

## License

[MIT](LICENSE)
