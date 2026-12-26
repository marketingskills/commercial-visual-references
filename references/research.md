# The visual researcher’s brief

Start with the director’s unresolved choice. Write a short assignment that another researcher could act on. Keep a working pool separate from the pitch.

> We need to feel a parent relinquish control in a parked car. Find a moment when a hand waits for another hand to take the weight, then lets go. See both wrists through the exchange. Seek a counterexample where the giver appears to drop the object. Leave out cars in motion. We have one window and two performers.

## Change where you look when the question changes

| Unresolved decision | First place to look | What to bring back |
|---|---|---|
| Who belongs in this world? | Documentary portraits, trade footage, local photographers, casting or recce material | A habitual gesture, lived-in detail or relationship. Record its context. |
| Where does the eye go first? | Editorial photography, paintings, location stills, frames viewed at delivery size | An intact frame with foreground, subject and competing bright areas identified |
| How can we suggest two eras? | Family albums, repeated street photography, a return to the same set | Two views with a fixed feature and a meaningful change. Exclude incidental period styling. |
| What makes the joke land? | Observational comedy, reaction shots, rehearsal takes | The setup, action and first response in order. Check whether a hold or cut delays recognition. |
| What makes a product desirable? | Manufacturing footage, use in real hands, macro photography, physical samples | Contact, texture under light, scale and consequence. Identify which attribute survives a small crop. |
| How does the impossible feel real? | A physical counterpart, breakdown, lab or tabletop test | Reference for weight, deformation, shadows or recovery. Separate shape from physics. |
| Does the audience see what the product did? | Approved screen recording, real interaction, a legible demonstration in another category | Before, input, visible result. Keep the decisive field clear of fingers, reflections and platform overlays. |

### A practical search pass

- Search existing work by purpose first. If KinoRef is connected, inspect the available tool schema. Try `find_references` with the intended effect, then `view_frame` for shortlisted IDs. Use `inspect_sequence` or `inspect_motion` where available. Compare `find_work_alikes` for the same job with `find_look_alikes` for continuity. Preserve source, timestamp and ID. Treat labels and setup estimates as hypotheses. Reading a library does not require saving a Look.
- For web pulls, pair ordinary language with concrete scene vocabulary. For the handover try “passing relay baton close-up hand release slow motion”, “watchmaker handing watch to customer side view” and “two hands holding same cup documentary photography”. Use image search for discovery, then open the maker’s portfolio, original project or credited archive. Search the named work with director, cinematographer, editor, treatment, storyboard or behind the scenes to check production claims.
- If the results all resemble the category, remove the product noun. If they share the right colour but communicate the wrong event, replace the adjective with a verb. If an exact match cannot be found, combine evidence for separate variables and sketch the missing shot. Never attribute the combination to a source.
- For local footage, inspect a contact sheet first, then the candidate passage at speed. Record the version and whether time refers to the source or the proposed cut. An example sampling command for an accessible local file follows. Change the range and density to suit the motion. Inspect the exported strip.

```sh
ffmpeg -v error -n -ss 00:00:12 -i input.mp4 -t 2 -an -vf 'fps=3,scale=320:-2,tile=6x1' -frames:v 1 strip.jpg
```

A strip is a sample. Inspect consecutive source frames for contact or an exact edit. If you have only a still, limit the claim to the still. Keep a link and locator for material you cannot include. Label generated frames as proposals and keep them separate from research evidence.

### An illustrative edit, with no claimed source

Suppose the relay footage shows the outgoing runner looking forward while the incoming hand finds theirs. A jeweller’s still shows the weight of an object across two open palms. The first suggests trust but the speed reads as urgency. The second solves contact but suggests a sale.

Direct a third situation. A parent watches the road ahead in a stationary car. Their adult child reaches across the console. Both hands carry the keys until the ring stops swinging. The parent lets go without looking down. Keep the low hand position from the still and the forward gaze from the relay. Drop the counter, display lighting and running pace.

Shoot two fixed takes with the same hand positions. Vary only the instant of release. Compare at normal speed with the preceding glance. Reject the take where the receiver appears to snatch the keys. If the exchange already reads, stop collecting hands. Spend the next search on the driver's response.

### Decide what survives

Use a working note per candidate when the pull is large.

```text
Question / beat | source + version + locator | what is visible | likely effect
What to take | what to exclude | new direction | keep / reserve / cut + reason
```

A spare is valuable if it solves a real contingency such as losing a location. End the search when the live decisions have evidence and the next uncertainty requires a test. Keep unresolved gaps explicit. If the user asks for abundance or exploration, preserve the broader pool separately.
