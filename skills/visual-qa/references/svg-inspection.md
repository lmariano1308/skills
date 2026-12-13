# SVG inspection checklist

1. Open a cold mobile deep link before lazy artwork loads. Record the anchor offset and active beat on arrival and after loading. Flag any visible jump or reset to the opening beat. Repeat from the page top.
2. Scroll through every threshold in both directions. Log the ordered IDs, caption and active device. Pause between beats, resize across the breakpoint and repeat. Check that the highlight matches the new scroll position.
3. Inspect both ends of each cable at rest and during reveal. Temporarily hide the foreground device in the inspection view to locate the cap, then restore it. The stroke must run continuously into the silhouette and the opaque fill must cover the cap. Check for gaps and exposed tips after resize. A bounding box can include transparent pixels.
4. Select a nonadjacent station by touch and keyboard. Scroll across a threshold and resize. Confirm the caption and selected control still match the manual choice and focus stays visible. Resume and expect the current scroll beat immediately. Repeat with reduced motion.
5. Test a grid with fewer items than columns and an incomplete final row. Tab forward and back. For wrapping navigation, press ArrowUp at index zero with two items and five columns. Expect index one. Normalize negative remainders with `((index - columns) % count + count) % count`. Skip navigation when empty.
6. Attach viewport, input, expected and observed IDs, anchor offsets and close-ups of failed joins. Mark unobserved cases as untested.
