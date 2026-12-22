# Colour and perception

Start with the product's existing palette. Choose surface and text colours together, then assign accents and status colours. Check each pairing in the actual interface, including focus, selection, and error states.

## P0

For web interfaces, use [WCAG 2.2 AA text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html) and [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

| Check | Minimum contrast ratio |
| --- | --- |
| Normal text | 4.5:1 against its background |
| Large text (at least 18 pt or 14 pt bold) | 3:1 against its background |
| Visual cues needed to identify controls, states, and meaningful graphics | 3:1 against adjacent colours |

Check the rendered colours in each supported theme. Pair colour with a [second visual cue](https://www.w3.org/WAI/WCAG22/Understanding/use-of-color.html), such as a label or icon, when it conveys meaning.

## P1

Apply these to clarify meaning, keep colour roles consistent or create a mood that suits the product.

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Colour coding** | Ask which differences people need to spot quickly. Give those differences consistent colours and a second cue, such as a sign or label. | All |
| **Categorical colour** | Use distinct hues for groups of equal importance. Keep each group's colour stable when items move or filters change. | All |
| **Selective emphasis** | Highlight the value that changes a decision. Keep routine values neutral and readable so the exception stands out. | All |
| **Visual encoding** | Use position or length to compare amounts, direction to show change and hue to distinguish groups. Keep exact values where precision matters. | All |
| **Perceptual grouping** | Repeat a colour and symbol across related views. For example, carry a category’s icon and tint from the picker to the item after selection. Keep the label visible. | All |
| **Colour harmony** | Choose hues that work together while keeping actions, surfaces, and status indicators distinct. | All |
| **Tonal palettes** | Build lighter and darker shades for surfaces and controls. Preserve their hierarchy across interaction states. | All |
| **Chroma** | Use vivid colours to guide attention and muted shades to reduce competition from surrounding elements. | All |
| **Perceptual uniformity** | Adjust palette steps until they look evenly spaced. A colour space such as OKLCH can help. | All |
| **Simultaneous contrast** | Compare a colour on its actual backgrounds. Adjust it where its surroundings change the intended emphasis. | All |
| **Colour temperature** | Compare warm and cool tones in context. Choose a balance that fits the intended mood. | All |
| **Colour psychology** | Check colour associations against the audience, culture, and task before relying on them. | All |

## P2

If accents compete or categories blend together, try a different balance of hues. Check the result with real content.

| Concept | What to consider | Platform |
| --- | --- | --- |
| **60–30–10 rule** | Try a rough split of 60% dominant colour, 30% secondary, and 10% accent. Adjust it to suit the hierarchy. | All |
| **Complementary colours** | Use opposing hues to distinguish elements. Vary their intensity so the main action stands out. | All |
| **Analogous colours** | Use neighbouring hues for cohesion. Keep different states distinct through lightness, shape, or labels. | All |

## P3

Consider an adaptive palette when personalisation matters. Test the range of colours the system can produce.

| Concept | What to consider | Platform |
| --- | --- | --- |
| **Dynamic colour** | Preserve contrast, brand cues, and status meanings when system or user colours change. | All |
