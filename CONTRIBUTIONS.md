# Contributions and review

## Research snapshot v0.1.0

**mornrose** is the GitHub pseudonym used for attribution. The human contributor chose the research directions, posed follow-up questions, requested literature searches and critical reviews, and decided which materials to publish and how to license them.

**AI assistants** developed the proposed mathematical arguments, drafted the manuscripts, searched for related work, wrote the verification programs and prepared the repository. Separate AI sessions examined the drafts for errors and helped revise the arguments. Those sessions used models from the same family.

The [review notes](prime/Review.md) describe the checks and revisions for the main argument. The [verification runner](verify_snapshot.py) compares finite computations with saved records. The asymptotic and analytic arguments remain candidates for independent mathematical review. External peer review, formal verification and a determination of priority remain outstanding.

## Citing a particular result

Use [CITATION.cff](CITATION.cff) for the snapshot. For an argument, add the manuscript path and section. For a computation, give the program, its arguments and the corresponding record. For example, [prime/three_levels.py](prime/three_levels.py) produces [prime/three_levels.txt](prime/three_levels.txt).

The [license guide](LICENSE) describes the terms for reuse. Citation suggestions add no conditions to those terms.
