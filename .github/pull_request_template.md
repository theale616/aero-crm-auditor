## Summary

<!-- Describe the change and its motivation. -->

## Change type

- [ ] Feature
- [ ] Bug fix
- [ ] Documentation
- [ ] Refactor
- [ ] Tests
- [ ] Maintenance

## Verification

- [ ] `ruff check .`
- [ ] `ruff format --check .`
- [ ] `mypy`
- [ ] `pytest`
- [ ] Relevant documentation and `CHANGELOG.md` updated
- [ ] Unit tests use synthetic data and do not require a simulator or network

## Safety and architecture

- [ ] Domain logic remains simulator-agnostic
- [ ] No secrets, real credentials, or raw audio/flight recordings added
- [ ] Aviation procedures are backed by authoritative references
- [ ] External API calls do not block telemetry reception

## Reviewer notes

<!-- Note risks, follow-up work, or manual verification needed. -->
