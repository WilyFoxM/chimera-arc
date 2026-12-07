# Chimera ARC

Chimera ARC is the planned integration wrapper that makes [ARC Core](https://github.com/WilyFoxM/arc) convenient to use in a project. Its intended responsibility is project integration and service state: indexes, logs, hashes and related operational information in a `.chimera` file.

## Status

This repository currently defines the direction; it does not yet contain a working wrapper or implement `.chimera`. The current ARC repository includes an older experimental prototype whose SQLite workspace stores observations and relations as well as operational data. That workspace is not an implementation of the proposed `.chimera` boundary.

The file format, schema, versioning, index rebuilding, log retention, concurrency, portability, recovery and migration from the prototype are open design decisions. Neither original binary contents nor analysis results are assumed to belong inside `.chimera`; ARC representation and persistence are to be designed separately.

ARC Merge, ARC Query/Context, ARC Bridge, backend analysis and the common code representation are ARC concerns. Other ideas remain concepts until separately designed and implemented.

## License

MIT, see [LICENSE](LICENSE).
