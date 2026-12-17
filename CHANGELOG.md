# Changelog

<!-- next-version-placeholder -->

## v20261107.0.post1 (2026-12-17)

### Fix
* keep the class type through Dispatcher.register_for (dialects were typed as plain type)

## v20261107.0 (2026-12-17)

### Build
* pin pydal==20261107.0 (stub changes: add QueryParseError, DialectOp, Set.subselect and pydal.__all__)

## v20260520.0 (2026-12-14)

### Build
* pin pydal==20260520.0 (no API changes)

## v20260519.1 (2026-12-14)

### Build
* pin pydal==20260519.1 (stub changes: add missing TABLE_ARGS to pydal.base)

## v20260313.1 (2026-12-14)

### Build
* pin pydal==20260313.1 (no API changes)

## v20260216.1 (2026-12-14)

### Build
* pin pydal==20260216.1 (no API changes)

## v20260118.1 (2026-12-14)

### Build
* pin pydal==20260118.1 (no API changes)

## v20260110.1 (2026-12-14)

### Build
* pin pydal==20260110.1 (no API changes)

## v20251207.1 (2026-12-14)

### Build
* pin pydal==20251207.1 (no API changes)

## v20251115.1 (2026-12-14)

### Build
* pin pydal==20251115.1 (no API changes)

## v20251109.1 (2026-12-14)

### Build
* pin pydal==20251109.1 (no API changes)

## v20251018.1 (2026-12-14)

### Build
* pin pydal==20251018.1

## v20251012.3 (2026-12-14)


Re-release of 0.2.0, starting the switch to pyDAL's versioning: pydal-stubs `vX.y`
describes pyDAL `vX.y` and requires exactly that version (`pydal==vX.y`). Stub-only
fixes are released as `vX.y.postN`. The stubs themselves are unchanged from 0.2.0.

### Fixes
- Project URLs now point to `educationwarehouse/pydal-stubs`.

## v0.2.0 (2026-09-21)

### Feature
* **stubs:** expand pyDAL API coverage and preserve DAL compatibility

### Documentation
* **readme:** document typed API and DAL compatibility model

## v0.1.0 (2026-09-21)

### Feature
* **stubs:** add initial PEP 561 type stubs for pyDAL
