# Design a gesture before animating it

## Start with the character

Draw the whole figure at rest, halfway into its most demanding action, at contact and on release. Look at the silhouette at the final viewing size and the actual joint shapes up close. Trace each visible hand back through wrist, elbow and shoulder, including the idle side. Decide where an arm emerges from a rounded or nonhuman body. Give the resting arm a natural bend and a reason to be where it is. Choose proportions that look right at rest before positioning the target.

Look at the painted arm with the joint guides hidden. At rest, can you follow the sleeve around the elbow, or does the forearm seem to sprout from the torso? Check width and contour on both sides of every seam. Give the fabric room to fold over a hinge. Inspect the last few frames into rest and the first few out. A sudden change of outline can come from layer order even when the motion data is smooth.

Act out the motion. Which way does the elbow point? Where is the thumb? Which surface touches, bears weight or lets go? A small lean, a step, a nearer contact or a different gesture may solve a strained reach. Keep the upper arm on the intended side of the torso. Pass the forearm in front only when the gesture brings it there. Attach the head to a pivot at the neck, shoulders to the torso, and tails to their roots. Rotate about those pivots. Independent paths for the face, coat and hands can separate the character even while the paint still overlaps.

Keep the same segment lengths through the gesture. Use depth to turn a limb toward the viewer. Preserve the direction of the bend through the middle of the motion, including a nearly straight arm. Derive the hand angle from the forearm plus a modest wrist turn. Draw individual grips and check which fingers pass behind the prop. For a loaded hand, locate the supporting palm under the weight and trace the thumb back to that palm. Check that the grip still reads as a hand at thumbnail size. Match the shape and construction of paired gloves while drawing each for its own task. Observe the same logic for wings, claws, knees and other articulated parts according to their own anatomy.

## Studio contract

Each entry in movie/story.cjs pages has a rig field. List every visible articulated side, including a far paw whose sleeve is occluded. List important body attachments separately. Use an empty object for a scene without articulated parts. For entrances and exits use a function of the frame state returning the profiles currently on stage. Keep tracking a concealed joint if part of that limb is visible. Set the expected list from the staging, independently of which draw calls happened. Review it against the images. The renderer cannot infer a missing figure from pixels.

For a character animated on the jacket or during a turn, export `outsideRig(o)` from story.cjs for frames without an active spread. For example, the starter paints the front when `Math.cos(Math.PI * o.q) > .0001`. Return the cover profiles then and an empty object while they are hidden. A flat printed illustration needs visual review only.

Use actor coordinates before the fold, body translation, rotation, scale or mirror. All points are [x,y] or [x,y,z] with positive depth toward the viewer. All angles are radians, measured clockwise from the positive x axis in the drawing. Side is the sign of the turn from upper arm to forearm in this local view. Choose it from the reference pose, independently for each side. Lengths end at the wrist pivot, excluding fingers and props.

### Check matching limbs

Start a matching pair from the same segment lengths. With two limbs and any number of pins, the studio pairs the limbs automatically. With more than two, give each pair its own label on both profiles, such as `pair: 'singer arms'` and `pair: 'singer legs'`. A named pair can have one visible member. Set `pair: false` for a genuinely unpaired limb, two unrelated single arms or a deliberately asymmetric design. Individual joint checks still run.

The studio flags a segment more than 20% longer than its counterpart. It compares the lengths before projection, so an arm can turn towards the viewer using depth. If a hand falls short, move the target, shift the body or rethink the gesture. Check the drawing at rest too. Both arms can be equally long and still look wrong.

### Wire a pose

Here is a small wiring example for a single visible arm. The optional paint helper uses the gestures paint group. Replace the silhouette and artwork for the story.

```js
const D = require('./draw.cjs')
const A = require('./arms.cjs')
const rig = {near: {lengths: [100, 96], side: -1}}

function gesture(g, {local}) {
  const lift = D.e(local, 0, 0.8)
  const q = A.pose(rig.near, [760, 360], {
    angle: 1.15 - .65 * lift, flex: .38 + 1.32 * lift,
    lowerTilt: .54 * Math.sin(Math.PI * lift), wristTurn: .1
  })
  A.paint(g, 'near', q)
}
// Use {name: '...', hold: 72, rig, draw: gesture} as a page.
```

A.pose sets the shoulder direction, positive bend magnitude, optional upperTilt and lowerTilt in depth and wristTurn. For a planar grip A.reach(profile, shoulder, wrist, wristTurn) solves fixed lengths on the chosen side. It rejects unreachable and fully folded or straight targets. For a held object, calculate the wrist from the moving grip and check the painted contact throughout. Use a posed arm for a deliberate extension.

For your own artwork, call D.pose(id, {shoulder, elbow, wrist, hand}) once per visible arm per frame, using the points and hand heading that actually drive the paint. The heading points from the wrist toward the fingers. Account for the sprite's native direction. A.paint already records its own pose. If front and back layers split a grip, record once. D.logPose is only a diagnostic log.

For a neck or other joint, add a separate profile such as neck: {pin: 1} and call D.pose('neck', {base: collarSocket, tip: headPivot}). Map each point through its own piece’s transform into the same space. Repeating the same input point twice cannot detect drift. Use the same method for the shoulder if its parent moves separately. Inspect the paint at these pins as well.

Before extending the animation, add checks specific to the silhouette and task. Even a perfectly hinged arm can pass through a cheek. Plan the order of the forearm, far fingers, prop and near fingers. Compare the final composite with and without the prop. Keep a convincing visible path from sleeve to knuckles during pickup, carrying and release. For a right-side wave, the approved silhouette might keep the elbow outside the coat. In that gesture, check `test('elbow clears coat', q.elbow[0] > coatEdgeX, q.elbow[0] - coatEdgeX)` with both positions in actor space. A hug needs a different check. Use `contacts.overlap` on the actual layers at shoulder, elbow, cuff and palm. For a grip, test palm contact and finger contact separately, then inspect which layer is in front. Paint overlap alone cannot establish depth order.

## Test the action

Run `python3 film.py check`. For a silent rehearsal before scoring, use `python3 film.py proof --silent` and `python3 "$SKILL/scripts/review.py" out/proof-silent.mp4 --silent`. The normal proof and film keep their soundtrack. Inspect work/motion.json posture for counts by part. Missing, duplicate and unexpected poses fail with the frame number. movie/posture.cjs checks segment lengths including depth, the signed bend, flexion, wrist angle and adjacent movement relative to the shoulder. The studio repeats the checks in the video pass. Body translation, a cut or a gap between sampled stills must not masquerade as a joint jump.

The defaults are starting limits for the sample at 24 fps. A profile can set tolerance as relative length error, flex as a range of bend magnitudes, wristLimit and turnStep in radians, elbowStep in upper arm lengths per frame and wristStep in whole arm lengths per frame. Use measured limits from the character and action. If a deliberate turn in depth reverses the projected side, stage and inspect that passage separately with a suitable projection and depth check. Do not derive the expected sign or lengths from the current measured pose.

Watch the movement in order, then check consecutive crops at the fastest bend, closest fold, contact and release. Verify the wrist turns with the forearm, the elbow stays on its intended side, the idle limb stays attached and the palm meets the intended surface. Repeat after edits, including adjacent beats and the cover. A clean numeric check cannot judge whether a consistently long arm looks right or whether the scene reads.
