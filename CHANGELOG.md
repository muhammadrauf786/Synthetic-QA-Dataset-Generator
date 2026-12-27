# Changelog

## [0.1.0] - 2026-12-27

Initial public release, published 2026-12-27.

Repository created: 2026-08-02. First commit committer date: 2026-04-18, which predates repository creation and is labelled here for honesty, not as the release date.

### Added

- Synthetic QA dataset pipeline skeleton: chunk list in, question answer context records out, indented UTF-8 JSON export
- Mock generation with four fixed question templates and a canned answer, verified by running the demo on 2026-12-27
- Three unit tests, verified two pass and one error: test_empty_chunks passes None and raises AttributeError in generate_dataset
- Professional README and community files, with verified limitations including no LLM, no seed, duplicate pairs kept, no deduplication or filtering, and export that does not create parent folders
