# Motion and interaction

Check the first view, a common action and a change that happens without user input. Ask what people need to notice and what they can do next. If those answers are already clear, keep the interaction simple.

A settings switch might settle into place as the affected value updates. A photo story might carry an image into the reading view. Give each product its own pace.

Check how the layout changes the interaction. A wide view might need a brief highlight to connect a selection to a distant detail panel. On a phone, a transition into the detail view can help people retrace their steps. Choose the cue that makes the relationship clear.

## P1

### First view and data updates

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Entrance animation** | Introduce the focal element as the view opens. Skip repeated entrances when users return to the same state. | All |
| **Animated data visualisation** | Let a bar fill or a gauge settle to show magnitude. Display the actual value immediately. | All |
| **Value interpolation** | On updates, move from the current position to the latest value. Avoid restarting from zero. | All |
| **Staging** | Use position, contrast and motion as attentional cues. Give the main change a clear focus and keep unrelated elements still. | All |
| **Change highlighting** | Briefly emphasise an updated value without shifting the surrounding content. | All |
| **Threshold-based feedback** | Use the actual data and configured threshold to trigger a warning, independent of animation progress. | All |
| **Urgency signalling** | Match emphasis to severity. Keep a clear label and any corrective action visible while the warning applies. | All |
| **Alert fatigue** | Avoid repeating a warning on every refresh or when a value fluctuates around a threshold. | All |
| **Habituation** | Reserve distinctive cues for meaningful changes so routine activity does not compete with important events. | All |

For example, a capacity meter could show “67% used” immediately while the bar fills once to 67%. Keep the configured alert marker fixed, say at 80%. If the alert is already active when the view opens, show the warning immediately. If usage crosses the threshold later, draw attention to the change once.

### Interaction and navigation

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Spatial continuity** | Keep a visual anchor as users move between views. Make the return path easy to follow. | All |
| **Origin-aware animation** | Connect a menu or panel to the control that opened it through position and direction. | All |
| **Layout animation** | Help users track items as a list changes. Keep active targets and the reading position stable. | All |
| **Readability during transitions** | Keep important labels, values and headings legible. Avoid clipping text or overlapping outgoing and incoming words. | All |
| **Anticipation** | Hint at the next movement as input begins. For example, let an item lift on press without delaying the drag. | All |
| **Easing** | Try slow in and slow out between resting positions. Keep dragged objects directly under the pointer or finger. | All |
| **Motion choreography** | Keep related content in sync. For example, change a caption with its image so it never describes the wrong subject. | All |
| **Secondary action** | Let a supporting change reinforce the main action. A total can update quietly as the user checks an item. | All |
| **Follow-through** | Let related elements settle just after the main movement ends. Keep the next action available throughout. | All |
| **Motion consistency** | Reuse timing and direction for similar actions. Make forward and reverse transitions feel related. | All |
| **Interaction frequency** | Try the action several times in a row. Shorten or remove movement that gets in the way. | All |
| **Motion performance** | Check for stutter, late image swaps and layout jumps with realistic content. Keep input responsive under load. | All |
| **Gesture-driven motion** | Follow the gesture continuously. Use release speed and distance to settle or return. Keep a simple alternative. | Web-Mobile, Mobile App |
| **Hover feedback** | Indicate the target on pointer entry. Keep the same action discoverable by touch and keyboard. | Desktop, Web-Desktop |

## P2

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Pulsing animation** | A brief, gentle pulse can mark a new warning. Let it settle into a steady indicator. Skip the pulse with reduced motion. | All |
| **Progressive reveal** | Reveal related details in a useful order. Keep essential information and actions available from the start. | All |
| **Animated counters** | Count towards a total when the change itself matters. Show exact figures immediately when people need to compare or act on them. | All |
| **Spring physics** | Give a dragged or released object a sense of weight. Limit overshoot near reading and input areas. | All |
| **Squash and stretch** | Briefly compress or stretch a shape to suggest pressure or release. Keep labels and hit areas stable. | All |
| **Motion arcs** | Try a shallow curve when it helps users track an item moving to a new location after release. | All |
| **Exaggeration** | Amplify a subtle change that users might miss. Keep data values, proportions and urgency accurate. | All |
| **Shared element transitions** | Carry a recognisable item between views, such as a thumbnail opening into a photograph. | All |
| **Staggered animation** | Sequence a few related elements to suggest order. Keep all controls ready for use. | All |
| **Morphing** | Transform a familiar shape when the same control changes function or state. | All |
| **Haptic feedback** | Reinforce a meaningful threshold or outcome with a brief tactile cue where supported. | Mobile App |
| **Ambient motion** | Use subtle movement when it supports the atmosphere or communicates activity. Keep reading areas calm. | All |
| **Celebratory feedback** | Reserve expressive moments for meaningful milestones. Let users continue immediately. | All |
| **Scroll-driven animation** | Tie a reveal to the reader’s progress where it helps tell the story. Keep content accessible at any scroll speed. | Web-Any, Mobile App |
| **Parallax** | Use depth sparingly when layers help explain a scene. Provide a stable view with reduced motion. | All |

## Check the experience

- For threshold alerts, test an active warning on first load, changes in both directions and a refresh with unchanged data. Check that the warning appears, persists and clears at the right times without repeated pulses.
- Watch the whole action, including the return path. Check that the selection, focus and scroll position stay where the user expects.
- For complex transitions, use pose-to-pose planning. Check that the object stays recognisable at the start, at key intermediate states and at the end.
- Check the control while pressed and after release. Keep the new state visible through any tap highlight. Leave a clear confirmation after the movement ends.
- Try rapid input during a transition. The final state must reflect the accepted actions, even if an effect stops early.
- Try slow loading and failure where relevant. Show the press immediately and reserve confirmation for a known result.
- With reduced motion, remove unnecessary travel, zoom and looping. Keep status, selection and feedback clear without relying on animation events.
