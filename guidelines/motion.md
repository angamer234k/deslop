# Motion

## The default to question

Fade-up-on-scroll for every section, hover scale on every card, a glowing animated gradient background, and staggered entrance animations everywhere. Motion applied uniformly reads as decoration bolted on after layout.

## Defaults to prefer instead

- **Give every animation a job.** Motion should communicate: confirm an action (button press), show where something came from (menu expanding from its trigger), draw attention to what changed (new item sliding in), or explain spatial relationships. If you can't name the job, cut the animation.
- **Prefer fewer, faster motions.** Short (150–250ms for UI transitions), purposeful animations feel responsive. Long, slow, showy ones feel like a demo.
- **Respect `prefers-reduced-motion`.** Provide a reduced-motion path for every animation. This is craft, not optional polish.
- **Animate with intent on entry — once.** A single considered page-load transition can set tone. Every section fading up in sequence is the tell. Content should generally be visible without JavaScript.
- **Ease deliberately.** Default `ease` everywhere is an unmade decision; pick easing that matches the motion's character (ease-out for entries, ease-in for exits, slight overshoot only where it fits the brand).

## Things to watch

- **Hover states that move things.** `scale(1.05)` on every card. If hover feedback is wanted, try background/edge/brightness changes first; reserve scale for elements that read as pressable.
- **Infinite background animations.** Slowly pulsing gradient blobs behind everything. Costly, distracting, and a strong tell.
- **Parallax and scroll-jacking.** Rarely earns its complexity. If used, it must serve comprehension, not spectacle.
- **Layout-shifting animations.** Animating properties that trigger reflow (`top`, `width`, `height`) instead of `transform` and `opacity`. Janky motion is worse than none.
- **Loading as theater.** Skeletons and spinners everywhere by default; match the loading treatment to actual latency and content.

## When to break this

Some products *are* motion-forward: games, creative tools, brand sites with a strong identity. Then expressive motion is the point — commit to it consistently, keep performance solid, and still honor reduced-motion. The failure is motion as default garnish.
