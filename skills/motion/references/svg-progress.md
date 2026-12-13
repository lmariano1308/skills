# Reversible SVG progress

- Keep the anchor and reserved stage height in the initial layout. Lazy-load artwork inside that space. On direct fragment entry, read the restored scroll position after layout. Avoid an initial seek to zero or a second scroll to the anchor.
- Measure start and end in document coordinates. For positive travel, clamp (scroll position − start) / (end − start) to [0, 1]. For zero or negative travel, show the static sequence.
- Give each beat a start threshold. Select the last threshold at or below progress, including the last beat at 1. Derive cable reveal, device emphasis and caption from this value on every update. Seeking backward must clear later highlights without relying on prior events.
- Store a manual beat ID on pointer or keyboard activation. Keep focus on the control. Continue tracking scroll in the background. Render the manual beat until an explicit resume action clears it and displays the current automatic beat.
- Observe changes to the track and content above it. Late loading can shift the start without resizing the track. After layout, recompute travel and socket transforms, update progress and preserve any manual override. Dispose of observers and pending updates on exit.
- With reduced motion, release pinning and expose all captions in order. Let controls jump directly to their targets without interpolation.
