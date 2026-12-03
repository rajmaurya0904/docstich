# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v1.0.0/).

## [0.1.0] - 2025-02-25

### Added
- Initial release of `docstich`.
- Recursive directory scanning and file discovery matching configurable include/exclude glob patterns and respecting `.gitignore` rules.
- Token-optimized bundling into a single file with clear file boundary headers/markers.
- CLI console script (`docstich`) with options for output destination, gitignore skipping, custom patterns, and token/file statistics reporting.
- Comprehensive test suite covering file discovery, CLI execution, and bundling functionality.
