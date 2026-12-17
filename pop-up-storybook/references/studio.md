# Set up a film

Resolve SKILL from the directory containing SKILL.md. Quote paths, especially on macOS. Work in a new writable directory for each cut. The launcher refuses to merge into an existing directory or render in the installed package.

```sh
python3 "$SKILL/scripts/start.py" "$PROJECT" --format landscape
cd "$PROJECT"
python3 film.py doctor
python3 film.py plan
```

The tested environment is Python 3.10, NumPy, Pillow, SciPy, a C++17 compiler, Node 22, @napi-rs/canvas, FFmpeg with libx264 and AAC, and ffprobe on macOS. The starter looks for project-local modules and the Codex runtime. If dependencies are missing, install only in the project. Use a project virtual environment for the Python packages in `requirements.txt`. Run `npm ci` in the new project to install the locked Node dependencies. The first paint pass compiles two local libraries. Apple fonts are external. For other systems set STORY_FONT to a suitable installed serif font file and check lettering and line breaks. The runtime is offline after setup. The starter copies the studio’s MIT notice to `STUDIO-LICENSE.txt` in each project. Keep it with the reusable code.

## Pick one native stage per project

For a vertical book use `--format portrait` on the same launcher. Omitting the flag selects landscape. Use a different destination for each edition. Width changes sampling resolution only. Both cameras stay fixed.

| Coordinate or output | Landscape | Portrait |
| --- | --- | --- |
| Surround and stage | 1600 × 900, spine x = 800 | 900 × 1600, spine x = 115 |
| Jacket drawing | 772 × 722, hinge x = 20 | 787 × 1327, hinge x = 41 |
| Printed leaf | 752 × 718, local fold x = 14 | 806 × 1432, local fold x = 18 |
| Inside composition | One drawing across both leaves | Right-hand action centred near x = 476 |
| Turn | 20 frames across the spread | 32 frames curling from the lower right |
| Proof and master | 960 × 540 and 1920 × 1080 | 540 × 960 and 1080 × 1920 |
| Optional width | Multiple of 16 | Multiple of 18 |

The cover callback draws at jacket size. The spread callback always receives the whole stage. For landscape, call it once for both pages and keep the horizon continuous through the middle. For portrait, place the important art roughly inside x = 160–795. Budget for the visible lining, cut edges and room for words. Anchor the layers at their own folds. Check a full rise and collapse in each composition.

## Author the project

The project starts as a small neutral motion test. Replace its drawings, pages, timing and rehearsal score. Build the storyboard early with `python3 film.py look`. Inspect all the sheets it lists and enlarge important frames with `still`.

| Project files | Decisions |
| --- | --- |
| movie/design.json | Give the design a name. Set six-digit #RRGGBB colours for ground, board, spine, paper, light, ink, emphasis and accent. Choose the fallback type family. Keep the format set by the launcher. The fixed spine registers the jacket to the paper block. See geometry.json for both sets of dimensions. Python and JavaScript read this file. Changing it invalidates the painted layers. |
| movie/design.py | Paint the setting in `surround(p)` and the jacket in `cover(p)` at the sizes above. Compare the first two pictures in the `look` storyboard to see which parts of the setting remain visible after opening. For optional portrait marks use `margin(p,reverse)`. The plain board helper is optional. |
| movie/story.cjs | The decor(g,t,q,end) hook owns the whole field behind the binding. Draw ground or your own full-bleed layer, plus any animated setting. cover(g,t) uses the same painted front at both ends. Only for a deliberate closing change, accept the optional third argument end and draw the specific changed detail there. Export the paint groups and pages. Each page takes a unique name, hold in frames, draw callback and rig. Use rig: {} for a spread with no articulated limbs. See [Posture](posture.md) for a moving cast. Optional onTurn(g,{edge,angle,lift,t,j}) receives projected edge points. |
| movie/art.py and movie/studio.py | Paint a new plate with s.put(key,width,height,painter,seed). Use oval, shape, block, stroke, sl and dot on the painter's Page. See studies/sources/paint.py and pigment.cpp for pressure, grain and opacity. Keep the seed fixed over time. |
| movie/draw.cjs | sprite(g,key,x,y,{px,py,s,r}) places pivot (px,py) at (x,y). center uses the full painting centre. Use radians and a top-left origin. Cropping preserves pivots. Pair save and restore around transformations. |
| Cast and attachment | Draw a new cast to suit the brief. Use movie/posture.cjs for bends and exact reaches. See [Posture](posture.md) for rig, D.pose and body attachments. The optional gestures.py and arms.cjs demonstrate painted sleeves and cuffs. Adapt anchors, colour and proportions. For an optional bird study add --bird-study to start.py, use groups birdart and yaw with bird.cjs. No character renders by default. |
| Tests | Use D.pose(id,pose) for checked joints. Label matching limbs as described in [Posture](posture.md#check-matching-limbs). Use test(label,condition,value) for other checks. D.logPose(id,data) only records extra data. In movie/contacts.cjs, overlap(keyA,xA,yA,optsA,keyB,xB,yB,optsB,x,y) counts overlapping opaque pixels within an 88 × 88 box around a contact in the same local coordinates. Probe entry and exit too. |
| Type | See [Lettering](lettering.md) for a code-drawn alphabet, a title treatment and captions that leave the spine clear. Set the jacket once for both ends. Choose the size, weight, alignment and shape for this design. |
| Audio | Replace the rehearsal in music.py. Write the tune around a change the viewer can see. Decide where music yields to a prop or a pause. Time effects from the same frame cues as the drawing. See src/score.py for instruments and movie/foley.py for paper and other sounds. Call `group(family, key)` on a `Foley` instance with names from this film. New families start at 0 dB trim. |
| Delivery | film.py streams ordered frames to FFmpeg and verifies both tracks. Keep editable source separate from work, build, out, studies/tests, third-party packages and private material. |

Keep tabs empty by default. For an index that matters to the action, each entry in design.json tabs takes side (right in portrait, either side in landscape), y (200–764 in landscape, 209–1377 in portrait) and color (#RRGGBB). Check its reach on the open and closed book. These markers are independent of the D.tab figure transform. A ribbon, border or edge effect is an authored choice. Nothing in the hinge requires it.

## Storyboard

Choose frames where the viewer's understanding changes within a spread. Mark these on the page object beside `name`, `hold` and `draw`. Use `moments: [[localFrame, 'short description'], …]` in chronological order. Each frame is an integer from 0 through `hold - 1`, relative to the fully open page at 24 fps. Use the same timing constants as the action where possible. Include the before and after when the contrast matters. Choose as few or as many moments as the action needs.

`look` includes the covers, turns and marked poses in reading order. It writes `out/look.png`, extra numbered sheets as needed and a current index in `work/storyboard.json`. Without marks it takes several evenly spaced samples. Replace those guesses on story pages that depend on a particular gesture or change. Use the printed **global** frame numbers with `python3 film.py still`. Check whether the pictures tell the intended story with the labels covered. These choices only affect the preview.

## Book clock

Each entry in `story.cjs` → `pages` triggers a complete rise and fold. Every extra entry inserts a sheet turn. Put related beats in one draw function with a shared local clock. For a second entrance four seconds in, use `local - 4` for that figure and keep the original landmark positions, light and ambient clock. Derive sound cues from the same offsets. Check `film.py plan` against the intended turns before rendering. One entry gives zero interior turns. The same board opens and closes.

The timebase is 24 fps. The plan contains lead, opening hinge, spreads, turns, closing hinge and tail. Change lead, tail, hinge, rise and fold by exporting their frame counts from story.cjs. Each spread has start → ready → settle → end. The local clock reaches zero at ready. A negative local time is the pop-up entrance. u rises from 0 to 1 and falls before the next leaf. q is the opening of the boards. Use `python3 film.py pace` to inspect duration by beat. Optionally set `shut` for a different closing speed and set `rise` and `fold` on individual page entries. Derive score cues from the plan. Keep essential actions in the hold. Give each layer a physical hinge and allow a small overshoot only where it has room.

Choose the mechanism for each piece. Use `D.fold(g,x,base,u,draw,slant)` for a hinged insert. The last thin edge fades into the paper. Use `D.slide(g,top,base,k,draw,{drift:0})` to move an upright figure through a slot without flattening its face. Place the entire pose and its held props between top and base at rest. The clip ends at base. Hide the slot behind a foreground edge where useful. Check staged entrances and exits together. `D.cutout(g,closedPath,paintSheet)` leaves a window in the painted layer through which earlier artwork shows. Move both in the same paper coordinates. These helpers can be used alone or combined.

Use the same fixed view for every frame of the book. The director keeps the setting and pages at a constant scale. Keep the hinge, fold and turn transforms local to their paper pieces. Check two separated stationary landmarks inside the actual scene transform, before it is restored. `D.paperPin(g, id, [x, y], [pageX, pageY])` verifies a drawn point against its intended location on the active stage. Use a fold pivot during the rise and a second stationary point on the open set. Moving performers should be checked relative to their supports. Scene code that saves, zooms and restores the context can evade a camera check at the start and end of the draw call. Inspect the encoded images too.

Draw each attached part inside its support’s fold or slide, with any swing or rotation about the local joint. For a moving attachment call `D.supportPin(g, id, [x, y])` in the support’s drawing transform and `D.propPin(g, id, [u, v])` in the part’s own transform. Choose the two actual contact points. Register each end once per attached frame, including the rise and collapse. Use a distinct name for each pair. The camera rejects a missing end or half a design unit of separation. Check the `attachment` counts in `work/motion.json` against the intended interval. The checker cannot see a pair omitted at both ends. See the fastener in the neutral test.

The rigid front board in `binding.cjs` turns on a fixed axis. Its thickness and cream lining move with it. The back board and stack in `book.cjs` stay in place. Keep the head of both boards level at rest. The leaves dip gently toward the spine. The outline and the crease share `leafHead` in geometry.json. Keep the upper highlight fine and the warmer lining visible behind the leaf. Keep the square joint at the spine, the narrow printed edges and the contact shadow.

In landscape, the front board carries a cream endpaper and its backing. Both leaves are present on the first spread. Keep the paper plain on both sides of every curl. Only the illustration rises across the fold. The spread callback draws any lettering.

In portrait, the inside cover begins as plain lining. A turned sheet lands on it and returns with it on closing. Use `margin(p, reverse)` for optional permanent marks in this edition. These are the same ink and paper in flight and at rest. A mark on the reverse is reflected horizontally on the left. Use identical sheet sizes and deterministic seeds for both calls. The stock mechanism repeats the same pair of faces across turns. For distinct prints on successive leaves, key the bake and the resting layers to the sheet index together. Keep pop-up actors and captions in the spread callback.

The plan sets the midpoint of each turn. `curl.py` and `curl.cpp` project intermediate poses, and the flat endpoints use the resting plates. Use `plan.turnFrames` in JavaScript or `plan['turnFrames']` in Python to time the turn and its sound. Keep the evaluation seekable. For a travelling prop share its path and plan which side of the leaf occludes it.

## Listen before rendering

Run `python3 film.py sound` in the working copy to audition the mix without painting frames. It writes `mix.wav` and `notes.json` under `work/audition/`, separate from the film mix and the project’s own cue files. With the studio synthesiser, the note list includes timing, instrument and pitch for each scheduled note, excluding sound effects. Compare phrases by ear as well as by inspecting the notes. A match on a few notes alone tells you little. The rehearsal has a single timing note for each ready spread. Compose the actual music for a new story, keeping the book effects that fit. If revising a finished score, retime only the cues that need to move.

## Production loop

```sh
python3 film.py plan
python3 film.py look
python3 film.py still
python3 film.py still 0 47 83 121 165
python3 film.py check
python3 film.py proof
python3 "$SKILL/scripts/review.py" out/proof.mp4
# Make the creative comparison in the review guide. Recheck the chosen edit.
python3 film.py film
python3 "$SKILL/scripts/review.py" out/film.mp4
```

The numbered frames above belong to the sample. Use the current plan. A still command paints missing assets first. Palette, Python or C++ drawing changes invalidate the paint cache. Use “python3 film.py paint art” to explicitly refresh one group. For C++ changes on a copied project use a fresh build or ensure its compiled library is actually rebuilt. Only edit the working copy. The neutral test has one interior turn. Take its midpoint from the plan for the selected edition. Use the width rules above for custom renders.
