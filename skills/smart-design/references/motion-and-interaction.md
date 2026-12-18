# Motion and interaction

Start with one common action and one meaningful change of context. Ask what the user did, what changed and what they can do next. If those answers are already clear, keep the interaction simple.

A settings switch might settle into place as the affected value updates. A photo story might carry an image into the reading view. Give each product its own pace.

Check how the layout changes the interaction. A wide view might need a brief highlight to connect a selection to a distant detail panel. On a phone, a transition into the detail view can help people retrace their steps. Choose the cue that makes the relationship clear.

## P1

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Spatial continuity** | Keep a visual anchor as users move between views. Make the return path easy to follow. | All |
| **Origin-aware animation** | Connect a menu or panel to the control that opened it through position and direction. | All |
| **Layout animation** | Help users track items as a list changes. Keep active targets and the reading position stable. | All |
| **Readability during transitions** | Keep important labels, values and headings legible. Avoid clipping text or overlapping outgoing and incoming words. | All |
| **Easing** | Let a surface respond promptly and slow as it settles. Keep a dragged object under the finger or pointer. | All |
| **Motion choreography** | Keep related content in sync. For example, change a caption with its image so it never describes the wrong subject. | All |
| **Motion consistency** | Reuse timing and direction for similar actions. Make forward and reverse transitions feel related. | All |
| **Interaction frequency** | Try the action several times in a row. Shorten or remove movement that gets in the way. | All |
| **Motion performance** | Check for stutter, late image swaps and layout jumps with realistic content. Keep input responsive under load. | All |
| **Gesture-driven motion** | Follow the gesture continuously. Use release speed and distance to settle or return. Keep a simple alternative. | Web-Mobile, Mobile App |
| **Hover feedback** | Indicate the target on pointer entry. Keep the same action discoverable by touch and keyboard. | Desktop, Web-Desktop |

## P2

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Spring physics** | Give a dragged or released object a sense of weight. Limit overshoot near reading and input areas. | All |
| **Shared element transitions** | Carry a recognisable item between views, such as a thumbnail opening into a photograph. | All |
| **Staggered animation** | Sequence a few related elements to suggest order. Keep all controls ready for use. | All |
| **Morphing** | Transform a familiar shape when the same control changes function or state. | All |
| **Haptic feedback** | Reinforce a meaningful threshold or outcome with a brief tactile cue where supported. | Mobile App |
| **Ambient motion** | Use subtle movement when it supports the atmosphere or communicates activity. Keep reading areas calm. | All |
| **Celebratory feedback** | Reserve expressive moments for meaningful milestones. Let users continue immediately. | All |
| **Scroll-driven animation** | Tie a reveal to the reader’s progress where it helps tell the story. Keep content accessible at any scroll speed. | Web-Any, Mobile App |
| **Parallax** | Use depth sparingly when layers help explain a scene. Provide a stable view with reduced motion. | All |

## Check the experience

- Watch the whole action, including the return path. Check that the selection, focus and scroll position stay where the user expects.
- Check the control while pressed and after release. Keep the new state visible through any tap highlight. Leave a clear confirmation after the movement ends.
- Try rapid input during a transition. The final state must reflect the accepted actions, even if an effect stops early.
- Try slow loading and failure where relevant. Show the press immediately and reserve confirmation for a known result.
- With reduced motion, remove unnecessary travel, zoom and looping. Keep status, selection and feedback clear without relying on animation events.
