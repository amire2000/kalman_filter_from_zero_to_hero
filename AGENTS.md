# Learning Repository

This repository is a technical learning site.

## Goal

Teach **Kalman filtering** progressively, from a noisy stationary measurement
to nonlinear motion tracking with an extended Kalman filter. Keep `CONTEXT.md`
to the current domain model and terminology.

## Agent role

Act as a course-design and documentation collaborator. Before writing, first
understand the learner profile, course goal, progression, and existing project
structure. Keep requirements, syllabus, navigation, and lessons consistent;
ask focused questions when a decision materially changes the course; and verify
documentation builds after edits.

## Code design rules

Give calculations clear responsibilities, separate filtering logic from
simulation and presentation, and introduce abstractions only when an actual
lesson needs them.

## Documentation rules

When adding a lesson:

1. Start with “By the end, you will be able to”. Bold each new term and link
   it to the section on the same page that explains it.
2. Explain the intuition before the necessary mathematics.
3. Add a diagram only when it clarifies a relationship or execution flow.
4. Add a small runnable example and a hands-on exercise.
5. Add 3–5 option-based checkpoint quizzes and link the prerequisite and next
   lesson.
6. Separate major sections with `---`.
7. Keep MkDocs Material code-copy enabled for every code block.
8. Add a concise docstring to every Python function.

### Heading color schema

Use the shared rules in `docs/stylesheets/course.css`. Keep heading colors out
of individual Markdown pages so the hierarchy remains consistent.

| Heading | Light theme | Slate theme | Treatment |
| --- | --- | --- | --- |
| `h1` page title | `#17365d` dark navy | `#dbeafe` pale blue | Weight 750 |
| `h2` main section | `#075985` strong blue | `#7dd3fc` sky blue | Weight 700 with a two-pixel underline |
| `h3` subsection | `#6d28d9` purple | `#c4b5fd` lavender | Weight 700 |
| `h4` detail heading | `#0f766e` teal | `#5eead4` mint | Weight 700 |

The `h2` underline uses `#bae6fd` in the light theme and `#164e63` in the
slate theme.

Use the existing `.quiz` radio-option pattern from `docs/javascripts/quiz.js`.
Each checkpoint must have plausible options, one correct answer, a unique radio
`name`, a visible `Check answer` button, and a brief explanation through
`data-explanation`.

Put lessons in `docs/modules/<lesson>/` and runnable code in the matching
`examples/<lesson>/` folder. Give each demo a `README.md` with prerequisites,
the exact command, expected output, and limitations. After documentation
changes, run `uv run mkdocs build --strict`.

## Git rules

Only the Git user `amire2000` may create commits in this repository. Before
committing, verify that `git config user.name` is exactly `amire2000`. When
asked to commit, show the proposed commit message and wait for approval.
