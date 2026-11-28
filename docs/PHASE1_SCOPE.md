# Phase 1 scope and acceptance criteria — updated for Eng. Basamala's latest message

## Current implementation baseline

- FR-01: Predict annual charges from 6 customer inputs with an existing saved model.
- FR-02: Validate inputs.
- FR-03: Save predictions in a local SQLite demo database.
- FR-04: Show prediction history.
- FR-05: Compare hypothetical scenarios.
- FR-06: View statistical dashboard.
- Automated tests already exist. Original ML model is reused; the UI does not train on the test set.

## Mandatory Phase 1 engineering workflow (must be performed on GitHub)

- **PM-01:** Active GitHub Projects board with Todo/In Progress/Done and all work visible.
- **PM-02:** Each Issue has assignee, priority, due date, estimate and milestone; maintain backlog.
- **PM-03:** Real feature/bug Issues with descriptions, progress updates and resolutions.
- **PM-04:** Each of 4 members authors actual source changes, feature branch and meaningful commits.
- **PM-05:** Each change goes through a PR linked to its Issue, reviewed by a peer, cleanly merged.
- **PM-06:** GitHub Actions runs Python tests on push and PR. Show successful CI runs.
- **PM-07:** Functional app can be demonstrated live during discussion.

## Later Phase 2 (from earlier message)

Full UML diagrams, SRS, comprehensive automated test coverage, deployment and CI/CD deployment pipeline. **Basic automated CI testing is already required in Phase 1 by the latest message.**

## Educational limitations

Prediction is not a medical assessment or insurance price quotation. The SQLite demo is local, with no user authentication. Never enter real personal/medical data. Hosting for Phase 2 will need careful data privacy and persistence planning.
