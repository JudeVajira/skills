---
name: smart-design
description: Design, build, or review desktop, web, and mobile interfaces. Match composition, density, typography, colour and motion to the product and audience. Refine UI copy, microinteractions and moments of delight. Check scannability, accessibility and perceived performance.
license: Apache-2.0
---

# UI/UX priorities

Identify who uses this screen, what they need to decide or do, and how often. Check the brief, real content, nearby screens, and existing design system. Start with simple changes that have the most impact on the main task.

Before choosing a layout, ask what people need to read together, compare or find again. Check whether those relationships stay clear when the content, screen size or task changes.

Use [Composition and typography](references/composition-and-typography.md) for new screens, redesigns, responsive layouts, UI copy and fine alignment. Use [Colour and perception](references/colour-and-perception.md) for palettes, contrast, themes and differences people need to spot at a glance.

## How to prioritise

Use this scale throughout the skill and its references. Treat examples as starting points. Choose solutions that fit the task and platform.

- **[P0](#p0)** — Fix barriers to access, understanding and task completion first. Protect essential information and user input.
- **[P1](#p1)** — Include visual craftsmanship, clear grouping, responsive feedback and purposeful motion in every relevant design pass.
- **[P2](#p2)** — Address a specific difficulty in the existing task. Choose the simplest effective solution and check that it helps.
- **[P3](#p3)** — Consider optional capabilities, optimisations or special effects after simpler improvements. Weigh the benefit against effort and added complexity.

In reviews, label findings P0–P3 by their impact on the actual task. Lead with the highest priority. The tables give defaults. A spacing issue that hides a critical value is P0. Bulk actions move up from P3 when the main task is approving hundreds of records together.

## Creative freedom

When the brief leaves the visual direction open, consider two contrasting compositions before choosing one. Give the screen a recognisable character drawn from its subject. Let typography carry some of that character through scale, weight, rhythm or an expressive headline break. Keep controls and working text easy to read. Preserve a bold choice when it helps the design feel specific to this product, and drop decoration that competes with the task.

## Design for delight

Consider how the product should feel at first glance, during an action and on a return visit. A detail can earn its place through beauty, personality or the pleasure of using it. Explore subtle responses to a person’s presence, movement or input. Match the intensity to the audience, task and frequency of use.

A dashboard can feel satisfying when a filter smoothly reshapes a chart while its labels stay readable. A portfolio can invite exploration through artwork that responds to the pointer. Choose what suits this product.

## Motion and responsiveness

**Look for missed interactions.** During design and review, [follow one item](references/motion-and-interaction.md#follow-a-change) from the action or event that changes it to the visible result. Where does a press feel flat, an item disappear abruptly or an update leave people guessing? Look for a response that could only belong to this product.

**Match motion to its trigger.** Give clicks, taps, keyboard actions and navigation quick, local feedback, even hundreds of times a day. Let the next input take effect immediately. For movement that repeats on its own, check whether it keeps drawing attention away from reading or work.

**Make the first experience memorable.** Give a first visit, a first success or an important milestone a distinct focal moment. Let a chart draw on arrival, an illustration come to life or a finished result take centre stage. Preserve motion that works. Let text settle for reading and keep the next action available.

Let brief transitions run without playback controls. Respond on contact and keep the next action available. For an automatic showcase, start gently on view and make Pause easy to reach. Honour a pause until the user resumes. Use [Motion and interaction](references/motion-and-interaction.md) for playback, animated data and expressive feedback.

Use [Interaction patterns](references/interaction-patterns.md) for ideas when refining controls, lists or transitions. Adapt a pattern or invent a better fit. Keep the interaction easy to understand and enjoyable to repeat.

## Second design pass

Inspect the rendered design at representative screen sizes. For a redesign, compare the original and revised views with the same content, state and viewport. Which details made the original clear or distinctive? Check that the changes preserve those strengths.

**Check content and visual clarity.** Scan the screen before reading the details. Can you find the key fact, spot what differs and identify the next action? Cut repeated explanations. Where comparisons require reading whole paragraphs, try short labels, aligned values, icons or colour. Check that key differences remain clear without colour.

Try the main task. Critique the composition, hierarchy, typography, use of space and usability. Check that shorter copy still covers the facts and consequences people need to decide.

**Inspect key components in isolation.** Look at labels, badges and controls at actual size. Which details feel generic? Try a change to the type, spacing, icon or colour. [Compare the alternatives](references/composition-and-typography.md#review-a-component) alongside the surrounding content.

**Check the details in context.** Compare text baselines, icon positions, padding and gaps across similar controls and rows. Check the optical centring and visual weight of symbols beside text. Recheck alignment when text grows or wraps.

**Check for delight.** Does the interface feel alive? Which response feels specific to this product? Where could an ordinary action feel more satisfying? Try a detail drawn from the subject or artwork. Repeat the action several times. Does the detail still feel good?

Watch the first view at normal speed. Leave the screen alone while you read, then use it quickly. What keeps asking for attention? Does each input get a response? Interrupt or reverse an action mid-transition. For ongoing playback, watch a full change and test Pause and Resume. Test motion preferences separately. Refine the weakest aspect and watch it again.

## Platform key

- **All** applies across platforms.
- **Desktop** and **Mobile App** refer to installed desktop and mobile apps.
- **Web-Any** covers both **Web-Mobile** and **Web-Desktop**. For responsive sites, check both layouts.

Use the target device and input method to refine these defaults. Check touch targets and reach on touchscreen desktops, keyboard access on mobile devices with keyboards, and one-handed use on phones.

## P0

Can people understand the current state, make an informed decision and complete the task?

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Product context** | Match the screen to the task. Frequent operators need quick comparisons. New users may need cues and room to decide. | All |
| **Cognitive load** | Keep each step focused. Remove distractions, repeated decisions, and details users do not need yet. | All |
| **Information hierarchy** | Lead with what users need to decide. Keep supporting details close to the action they inform. | All |
| **Information completeness** | Identify the facts users need to decide or compare. Keep them visible together without opening each item. | All |
| **Scannability** | Use descriptive headings and short groups. Put comparable values in predictable positions across items. | All |
| **Signal-to-noise ratio** | Remove competing badges, dividers and callouts that make the key fact harder to find. | All |
| **Visual composition** | Arrange the main subject, supporting evidence, and controls in the order people use them. Recompose for narrow screens. | All |
| **Information density** | Keep comparisons compact. Give prose and artwork room when reading or exploring is the goal. Trim wasted space while preserving legibility and usable targets. | All |
| **Responsive prioritisation** | As space narrows, regroup key fields. Simplify competing details while preserving essential facts and the product’s character. | All |
| **Negative space** | Use gaps to separate groups, direct attention, or limit line length. Reclaim space that forces needless scrolling or separates a control from its result. | All |
| **Visual hierarchy** | Use size, position, and contrast to lead the eye from the key information to the next action. | All |
| **Typography** | Choose a legible face and a clear scale for headings, labels, values, and prose. Test actual words, numbers, and line breaks. | All |
| **Vertical alignment** | Align text, icons, indicators and controls within each row. When a label wraps, decide whether its icon belongs beside the first line or the whole block. | All |
| **Plain language** | Use familiar terms. Name actions by their outcome, such as “Save draft”. | All |
| **Content economy** | Keep instructions and labels concise. Preserve the product’s voice and make conditions, units and consequences clear. | All |
| **Redundancy reduction** | Cut explanations that repeat a label or visible result. Repeat context where it prevents mistakes or a trip back to another screen. | All |
| **Recognition over recall** | Show relevant options, previous choices, and reference values where users need them. | All |
| **Intuitive iconography** | Use icon-only controls for familiar, unambiguous, low-risk actions. Give other actions visible labels. | All |
| **Discoverability** | Make frequent actions visible. Offer a clear route to features hidden behind gestures or menus. | All |
| **Information scent** | Use labels and previews that help users predict where a link leads or what a menu contains. | All |
| **Primary action** | Make the next step easy to spot. Give secondary actions less visual emphasis. | All |
| **Platform conventions** | Follow familiar navigation, gestures, and control behaviour on each target platform. | All |
| **Accessibility** | Make the whole task usable with supported input methods and assistive technologies, including error recovery. | All |
| **Readability** | Keep lines easy to follow and text legible at normal and enlarged sizes. Prevent clipping and overlap. | All |
| **Contrast** | Keep text, controls, and state changes distinct even over images or changing backgrounds. | All |
| **Luminance contrast** | Measure contrast against the rendered background. Adjust each theme and state to meet the applicable threshold. | All |
| **Semantic colours** | Give actions, warnings, errors and successful outcomes distinct, consistent colour roles. Check that a shared accent does not mask an important difference. | All |
| **Colour independence** | Pair colour with labels, shapes, or icons so status and selection remain clear without colour. | All |
| **Colour vision accessibility** | Check which colours users may confuse. Vary lightness or add patterns to keep categories distinct. | All |
| **Figure–ground perception** | Keep the subject, text and active controls distinct from their surroundings. Check what competes for attention as backgrounds or states change. | All |
| **Accessible names** | Include the visible label in the accessible name, in the same order. Give icon-only controls an action name. | All |
| **Motion preferences** | Adapt travel, zoom and autoplay when someone requests reduced motion. Keep the result clear. For ongoing sequences, offer controls where people may want to pause, replay or set the pace. | All |
| **Keyboard navigation** | Support a logical keyboard path through the task. Let users operate and exit controls without getting trapped. | Desktop, Web-Any |
| **Focus management** | When a user opens an editor, make its controls the next keyboard stop. On close or failure, keep focus on a useful next action. | All |
| **Visible focus** | Give focus a distinct visual marker. Keep the focused control clear of sticky bars and overlays. | Desktop, Web-Any |
| **Touch targets** | Give small icons generous tap areas. Separate adjacent targets to prevent accidental taps. | Web-Mobile, Mobile App |
| **Error prevention** | Catch invalid input early, protect unsaved work, and prevent duplicate submissions. | All |
| **Sensible defaults** | Preselect common, low-risk choices. Leave consequential decisions to the user. | All |
| **User control** | Let people cancel a task, return to a previous step or pause long-running work where practical. Warn before discarding their work. | All |
| **Perceived latency** | Respond to input at once. When people must wait, show loading, meaningful progress and completion. Investigate silent waits near 400 ms (Doherty threshold). | All |
| **Immediate feedback** | Acknowledge taps, clicks and keystrokes immediately at the control. Confirm success only when the outcome is known. | All |
| **System status** | Keep pending work visible. If an action fails, explain what went wrong, retain valid input and show the next step. | All |
| **Context preservation** | Restore relevant filters, selections, scroll position, and unfinished edits when users return. | All |
| **Layout stability** | Reserve space for incoming content. Keep updates from moving controls under a pointer or finger. | All |
| **Responsive layout** | Reflow content and keep key actions reachable as windows resize, screens rotate, or the keyboard opens. | All |

## P1

What would make this screen clearer, easier to use or more enjoyable on repeat visits?

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Progressive disclosure** | Show essentials first. Reveal advanced options as needed. Keep costs, risks, and active overrides visible. | All |
| **Progressive onboarding** | Introduce features when users first need them. Let experienced users skip or dismiss guidance. | All |
| **Choice architecture** | Make trade-offs clear. Present alternatives fairly through labels, ordering, and defaults. | All |
| **Hick’s law** | Group similar choices by intent and keep options easy to compare side by side. | All |
| **Chunking** | Split long values or steps into groups people can remember (Miller’s law). Let the task determine group size. | All |
| **Jakob’s law** | Check how people do the same task in familiar products. Preserve the steps and outcomes they expect. | All |
| **Postel’s law** | Accept equivalent inputs, such as phone numbers with or without spaces. Ask for clarification when a value is ambiguous. | All |
| **Art direction** | Choose a visual character that suits the audience and brand. Carry it through type, imagery, colour, and spacing. | All |
| **Design preservation** | Identify the strongest parts of the existing design before changing it. Keep useful groupings, colour relationships and distinctive details as new features appear. | All |
| **Visual craftsmanship** | Inspect a repeated detail up close. Refine the type, icon weight and padding together. Check the result at actual size with both short and long labels. | All |
| **Component styling** | Adapt familiar controls to the product’s shapes, type and palette. Check that default, focused, pressed and disabled states remain distinct. | All |
| **Visual restraint** | Try a status as plain text, with an icon or with a coloured background. Choose the lightest treatment that still makes important changes easy to spot. | All |
| **Emotional design** | Choose the feeling that fits the moment, such as curiosity during exploration or confidence before a commitment. Match the tone, imagery and behaviour to it. | All |
| **Visceral appeal** | Look at the first view before reading. Use a striking crop, type treatment or composition to make a memorable first impression. | All |
| **User delight** | Make a routine action satisfying. A completed task can tuck itself into the finished group while the next task stays in reach. | All |
| **Hedonic quality** | Assess enjoyment separately from ease of use. When two versions work equally well, ask which people would look forward to using again and why. | All |
| **Visual cohesion** | Make the interface feel deliberately composed. Repeat visual cues across related areas so people can see how the parts fit together. | All |
| **Spatial efficiency** | Use space for the task. Keep useful comparisons in view and leave breathing room where it helps people read or focus. | All |
| **Design intentionality** | Give each visual choice a purpose. Keep details that clarify meaning, guide attention or express the product’s character. | All |
| **Distinctive design** | Draw a recognisable detail from the product itself, such as a route line that also shows progress. Keep familiar controls predictable. | All |
| **Visual salience** | Draw attention to the most relevant change or exception. Tone down competing decoration. | All |
| **Preattentive processing** | Use a shift in shape, size, position or colour to make an exception stand out before people read each label. | All |
| **Visual weight balance** | Match icon size and stroke weight to nearby type. Reduce the size, density or contrast of secondary elements that overpower the main task. | All |
| **Accent colour hierarchy** | Reserve strong accents for priority actions and states. Use quieter treatments for secondary elements. | All |
| **Theme adaptation** | Preserve emphasis, status meanings, and surface boundaries across light and dark themes. | All |
| **Line length** | Limit the width of prose for comfortable reading. Give comparisons and working surfaces the width they need. | All |
| **Numeric typography** | Try tabular figures. Keep a stable edge as digits come and go. Align decimal separators when precision varies. Keep signs and units with their values. | All |
| **Proportion and scale** | Size controls and content in proportion to their importance and the available space. | All |
| **Gestalt proximity** | Use relative spacing to show what belongs together. Check whether wrapping makes unrelated elements look connected. | All |
| **Visual rhythm** | Repeat spacing and type patterns so users can scan rows and sections predictably. | All |
| **Alignment** | Align related edges across rows and columns. Line up comparable figures by place value. | All |
| **Optical alignment** | Adjust the visible shape until it looks balanced within its bounds. An asymmetrical icon can look off-centre even when its box is centred. | All |
| **Optical spacing** | Compare the visible gaps between symbols, labels and values. Account for empty space inside icons and curved or angled edges. Preserve touch targets. | All |
| **Gestalt principles** | Use proximity and similarity to show relationships. Use continuous lines or alignment to guide scanning. | All |
| **Visual grouping** | Make it clear which details describe the same item and which item each action or message affects, even across separate areas. | All |
| **Aesthetic–usability effect** | Test whether users can finish the task without hesitation or mistakes, even when the screen looks polished. | All |
| **Affordance** | Support each action on the target device. Provide touch and keyboard access to controls revealed on hover. | All |
| **Perceived affordance** | Make interactive elements look actionable. Avoid styling static content like buttons or links. | All |
| **Signifiers** | Show how to use less obvious controls, such as a handle on a row that users can reorder. | All |
| **Symbol familiarity** | Use symbols people already know from their devices and everyday tools. | All |
| **Contextual iconography** | Pair a label or identifier with a familiar symbol when it helps people recognise what the value represents. Keep the symbol, label and value together. | All |
| **Semantic transparency** | Choose icons that suggest the intended action. Add text if the same symbol could imply a different action. | All |
| **Icon consistency** | Use the same icon for the same action across screens and toolbars. | All |
| **Contextual affordances** | Place an action beside the field or item it affects. Check that its scope stays clear when a long label wraps or a nearby value grows. | All |
| **Direct manipulation** | Let users move or edit items directly when useful. Offer another way to perform drag actions. | All |
| **Interaction cost** | Remove unnecessary steps, reuse valid input, and calculate values users would otherwise work out by hand. | All |
| **Fitts’s law** | Enlarge frequent targets and place them near the previous step to reduce pointer or finger travel. | All |
| **Spatial consistency** | Keep recurring controls predictable as content changes. When the layout adapts, preserve the cues people use to find them again. | All |
| **Feedforward** | Before users commit, show what will change, which items are affected, and any cost. | All |
| **Microinteractions** | Make a press, selection or toggle feel responsive at the point of input. Keep the result clear after the feedback ends. | All |
| **Perceived causality** | Connect the response to the exact input. A ripple can spread from the point of contact. For keyboard input, respond at the focused control. | All |
| **Purposeful animation** | Use motion to connect an action to its effect, guide attention or give the product character. | All |
| **State transitions** | Connect related states so users can follow what appeared, moved or disappeared. Keep stable parts still. | All |
| **Timing** | Start promptly. Keep frequent actions quick and subtle. Let larger changes take only as long as users need to follow them. | All |
| **Interruptible animation** | Let the next input redirect an active transition from its current position. Never queue outdated effects. | All |
| **Interaction continuity** | Preserve focus, cursor position, and active gestures while content updates in the background. | All |
| **Save status** | When edits can be mistaken for saved work, distinguish drafts from saved changes. Show delays or failures where the user is editing. | All |
| **Optimistic UI** | Show safe, reversible changes immediately. Wait for confirmation before showing “Saved”. If a change is rejected, undo only that change and keep newer edits. | All |
| **Progressive rendering** | Display usable sections as they arrive. Mark partial results until the remaining data loads. | All |
| **Skeleton screens** | Match placeholders to the final layout during noticeable waits. Skip them for near-instant loads. | All |
| **Latency masking** | Keep useful content visible and independent actions available. Show results as soon as they are ready. | All |
| **Empty-state guidance** | Explain the cause and offer a relevant action, such as creating a first item, clearing filters, or retrying. | All |
| **Touch ergonomics** | Place controls within reach so fingers do not cover the content users need to see. | Web-Mobile, Mobile App |
| **One-handed use** | Keep common phone actions within thumb reach for either hand without requiring a change of grip. | Web-Mobile, Mobile App |
| **Data provenance** | Show the source of key values. Let users trace totals or estimates to their inputs. | All |
| **Data freshness** | Show the last successful update. Flag stale values and refresh before time-sensitive decisions. | All |
| **Units** | Show units, currencies, and time zones beside values wherever ambiguity could affect a decision. | All |
| **Precision** | Show enough detail for the decision. Avoid rounding away important differences or implying false accuracy. | All |

## P2

Where might people repeat a step, miss a change or wait unnecessarily? Check the flow under those conditions. For example, protecting unsaved work is P0. Automatic reconnection is one P2 option when connections drop.

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Error recovery** | For complex failures, offer a way to resume at the affected step with valid input intact. | All |
| **Automatic reconnection** | Reconnect automatically after a drop. Preserve edits and show when the app is back in sync. | All |
| **Silent retry** | Limit background retries to temporary failures and actions safe to repeat. Surface persistent failures. | All |
| **Deferred error reporting** | Delay only non-urgent alerts during recovery. Report blocked tasks and risks to user data immediately. | All |
| **Forgiving interactions** | Make common slips easy to correct, for example by allowing users to restore recently deleted items. | All |
| **Undo** | Offer a clear way to reverse a completed change. Show any time limit before the option expires. | All |
| **Retry** | Let users retry with their input intact. Check uncertain outcomes first to avoid duplicate actions. | All |
| **Draft restoration** | Recover unfinished work after interruptions. Let users resume or discard a draft and explain when it expires. | All |
| **Contextual help** | Place a brief hint or example where users need it. Keep the task in view. | All |
| **Von Restorff effect** | Give an item worth remembering a distinctive treatment that sets it apart from similar items. | All |
| **Lazy loading** | Load deferred content as users approach it. Keep scrolling, search, and navigation working. | All |
| **Stale-while-revalidate** | Show cached values and their age when older data is still useful. Refresh in place and flag failures. | All |

## P3

Who would use or enjoy the addition? Would the benefit justify building and maintaining it?

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Keyboard shortcuts** | Offer discoverable shortcuts for repeated actions. Avoid conflicts with platform and assistive technology shortcuts. | Desktop, Web-Desktop |
| **Bulk actions** | Let users apply one action to multiple items. Show the count and clarify whether selection spans pages. | All |
| **Saved views** | Let users save and reopen frequently used combinations of filters, sorting, and columns. | All |
| **Surprise and delight** | Reward discovery with an unexpected detail, such as an illustration that reacts when a collection is complete. Keep the next action available. | All |
| **Playful interaction** | Invite low-risk exploration. Let people try a variation, see the result immediately and return to their starting point. | All |
| **Prefetching** | Prefetch likely next screens only when the expected time savings justify the data, battery, and memory cost. | All |
