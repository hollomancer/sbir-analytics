# Technical similarity between awards and patents — verification tasks

Design only. These tasks describe future work. Start when family metadata and two independent technical reviewers are available.
Start with the [notebook workflow](../../notebooks/README.md). Keep results exploratory and non-citable.
The references below map to the [acceptance criteria](requirements.md).

- [ ] 1. Check the snapshots and draw the sample. (R1–R2)
  - Verify that duplicate editions, related firms and calibration families cannot cross the split. Reconcile agency counts.

- [ ] 2. Freeze the ranked pool and reviewer packets. (R2–R3)
  - Verify that a shared firm name alone cannot change the masked packet. Check duplicate family and tie handling.

- [ ] 3. Calibrate and independently judge the technical pairs. (R3)
  - Verify that a different mechanism can receive grade 1 despite the same application. Preserve unresolved cases.

- [ ] 4. Replay the comparison. (R4)
  - Verify that one additional relevant family changes precision by 0.05. Check unknown bounds and seeded intervals.
