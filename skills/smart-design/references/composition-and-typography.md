# Composition and typography

## Match the screen to its job

The same product can need different layouts. A traveller choosing a train needs departure times, changes, and fares side by side. A traveller boarding it needs the platform, time, and ticket within reach.

| User goal | What to try |
| --- | --- |
| Scan or compare | Align the fields people compare. Keep identifiers and exceptions visible as the list scrolls. |
| Edit or operate | Keep the working area, relevant context, and effect of an edit in view together. |
| Complete a form | Group related questions. Place help, errors, and the next action near the input they concern. |
| Read or learn | Bound the text column. Use margins, headings, and line spacing to make the next passage easy to find. |
| Explore or choose | Give the product, work, or example enough space to show what makes it worth choosing. Keep the next step clear. |

## Preserve the decision across screen sizes

List the questions people need to answer at a glance. Check the same items on wide and narrow screens. For example, when comparing trains, can someone still see the fare, departure time, and number of changes together?

Try a second line, shorter labels, or aligned values before hiding a field. Keep currency and units with their values. Crop or reposition artwork to keep its focal point and the facts people need in view.

When comparing layouts, check which facts each row shows and how many extra taps it takes to find missing ones. Count visible rows only after checking that both layouts support the same decision.

## P1 content design

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Front-loading** | Start headings and list items with the words that distinguish them. Check what remains visible when a line is cut short. | All |
| **Microcopy** | Use short, specific labels and hints. For an error, say what the person can do next. | All |
| **Inverted pyramid** | Lead a summary with the outcome. Follow with the reason and supporting detail in order of importance. | All |
| **Self-evident design** | Use familiar controls and visible labels. Remove instructions that only describe how to operate the control. | All |
| **Just-in-time guidance** | Show a constraint when it affects a choice. Explain consequences before the user commits. | All |
| **Visual communication** | Show relationships with aligned values, diagrams or labelled icons when these are easier to scan than prose. Preserve the meaning for screen readers. | All |

For a report filter, “End date (optional)” may be enough. For a recurring task, “Leave blank to repeat indefinitely” explains a consequence the label alone cannot convey.

## Choose a direction

Use the existing identity where it works. When the brief leaves room, consider different ways to frame the actual content. A map can organise a walking guide around location. A sequence of landmarks can organise it around the next turn. Choose the relationship that helps this audience most.

Carry that choice into the details. A distinctive feature can be functional, such as a timeline with intervals proportional to duration. If replacing every name and logo leaves a generic layout, look for a useful cue in the subject, data, or workflow. Preserve familiar interaction patterns.

## Review a component

Inspect a component on its own, then put it back among its neighbours. For example, compare a booking status on a confirmation screen and in a list of bookings.

- **P0** — Can someone distinguish “Confirmed” from “Cancelled” without colour? Keep the status readable when the booking name wraps.
- **P1** — Try a checkmark beside “Confirmed” on the confirmation screen. In the list, try a stronger background for cancellations. Which treatment makes the exception easiest to find?
- **P2** — If staff keep opening bookings to find out why the status changed, try showing the reason beside the status. Check whether they can resolve the issue from the list.
- **P3** — A custom stamp animation could give the confirmation character. Weigh that benefit against the effort to build it and keep the next action available.

When adding information, compare the original and revised component at the same size. Check that a useful icon stays with its value and that new controls leave enough room for the main result.

## P1 alignment and spacing

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Baseline alignment** | Give adjacent text a shared baseline when it reads as one line, even if the sizes or weights differ. | All |
| **Icon-to-text alignment** | Centre inline symbols against the visible letterforms. Check arrows, chevrons and separators in the actual typeface. | All |
| **Typographic metrics** | Compare x-height and cap height with the icon. Check how ascenders, descenders and line height affect the space above and below the text. | All |
| **Pixel precision** | Inspect thin strokes, dividers and repeated edges at the target display scale. Correct unintended blur, gaps or shifts between states. | All |

In “Draft → Published”, check where the arrow shaft sits relative to the middle of the letters. Compare the visible gaps beside the arrowhead and the tail. If the arrow looks low or off-centre, inspect the glyph, line height and internal padding before applying an offset. Verify the result at larger text sizes.

## Check type and space in the rendered screen

Look at the desktop and phone layouts separately. What gives each one character at first glance? Check the balance of type, colour, imagery, and space at a small scale, then inspect line breaks, crops, and alignment at full size.

- **At a glance**, check what draws attention first. Reduce the weight of competing headings, panels, or artwork if they obscure the task.
- **At reading size**, try the longest meaningful label, a typical paragraph, and real values. Adjust the column width, line height, weight, or wrapping before reducing type size.
- **As values change**, pair a long name with the widest realistic value. Try a separate line for the value if they compete. Can the number grow without moving the control that edits the name?
- **On a wide screen**, check whether a narrow container hides useful comparisons. Give the work more room when it helps. Keep margins that protect focus or reading comfort.
- **During an edit**, identify the facts people still need. If an overlay obscures them, try editing in place, showing details alongside the list, or repeating key values in the editor. Keep the selection clear.
- **On a short screen**, try a more compact title or toolbar if it pushes useful work out of reach. Open the keyboard and trigger an error. Check that fixed controls leave the active field and its message readable.
- **With little and lots of content**, check that groups still read as groups. Keep space for genuine state changes. Remove empty slots that have no purpose.

Compare what people can find, read, decide and do. Judge the visual appeal separately. If both layouts support the task, which feels more inviting and distinctive?
