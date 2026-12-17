// Run with node --test tools/posture.test.cjs. No rendering packages required.
const {test} = require('node:test')
const assert = require('node:assert/strict')
const {pose, tracker} = require('../pop-up-storybook/assets/studio/movie/posture.cjs')

function harness() {
  const checks = []
  const rig = tracker((name, pass, detail) => {
    assert.ok(pass, name + ' ' + detail)
    checks.push(name)
  })
  const frame = (n, profiles, overrides = {}) => {
    rig.begin(n, profiles)
    for (const [id, limb] of Object.entries(profiles)) {
      const position = limb.pin != null
        ? {base: [0, 0], tip: [0, 0]}
        : pose(limb, [0, 0], {angle: .2, flex: .9})
      rig.record(id, overrides[id] || position)
    }
    rig.end()
  }
  return {frame, checks}
}
const left = {lengths: [100, 96], side: -1}
const right = {...left, side: 1}
const neck = {pin: .1}

test('two individually plausible arms can have incompatible proportions', () => {
  const rest = {lengths: [Math.hypot(74,38), Math.hypot(73,32)], side: -1}
  const reach = {lengths: [222, 206], side: -1}
  const {frame} = harness()
  frame(0, {rest, neck})
  frame(3, {reach})
  assert.throws(() => frame(6, {rest, neck, reach}), /paired lengths rest . reach segment 1/)
})

test('measure both segments, even if the combined lengths agree', () => {
  const {frame} = harness()
  assert.throws(() => frame(0, {left, right: {...right, lengths: [118, 78]}}), /segment 2/)
  assert.throws(() => frame(1, {right: {...right, lengths: [118, 78]}, left}), /segment 2/)
})

test('a foreshortened limb keeps its true lengths in depth', () => {
  const {frame, checks} = harness()
  const tilted = pose(left, [45, 90], {angle: .2, flex: .9, upperTilt: 1.2, lowerTilt: .8})
  frame(0, {left, right, neck}, {left: tilted})
  assert.equal(checks.filter(name => name.startsWith('paired lengths')).length, 2)
})

test('each character and limb type can have its own pair', () => {
  const {frame} = harness()
  const small = {pair: 'small arms', lengths: [25, 23], side: 1}
  const tall = {...left, pair: 'tall arms'}
  frame(0, {a: small, b: tall, c: {...small, side: -1}, d: {...tall, side: 1}, neck})
  frame(1, {a: small, b: tall, neck})
  frame(2, {})
  assert.throws(() => frame(3, {a: small, b: tall, c: {...small, lengths: [56, 23]}}), /paired lengths/)
  assert.throws(() => frame(4, {a: small, b: small, c: small}), /More than two/)
  assert.throws(() => frame(5, {a: left, b: right, c: small}), /Set pair/)
  assert.throws(() => frame(6, {a: {...left, pair: ' '}}), /non-empty/)
})

test('deliberately different limbs still get individual pose checks', () => {
  const {frame} = harness()
  const claw = {...left, pair: false, lengths: [180, 145]}
  frame(0, {claw, right})
  assert.throws(() => frame(1, {claw, right}, {
    claw: pose(left, [0, 0], {angle: .2, flex: .9})
  }), /upper length/)
})

test('a change of profile is rechecked, including at a scene cut', () => {
  const {frame} = harness()
  const rig = {left, right: {...right, lengths: [120, 96]}}
  frame(0, rig)
  rig.right.lengths[0] = 121
  assert.throws(() => frame(55, rig), /paired lengths/)
})
