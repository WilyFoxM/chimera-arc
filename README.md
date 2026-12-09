# Chimera ARC

Chimera ARC is an experimental project-integration wrapper for [ARC Core](https://github.com/WilyFoxM/arc). Its intended responsibilities include service state, indexes, logs and hashes, as well as transferable recipes for sharing analysis workflows and agent knowledge.

## Status

The first experimental command inventories an existing project directory without modifying it or importing anything into ARC:

```powershell
python -m chimera inventory 'D:\path\to\AssetRipper-export' > inventory.json
python -m chimera inventory 'D:\path\to\game' --hash > game-inventory.json
```

Run the command from this repository with Python 3. It emits JSON containing relative paths, file sizes, filename-based categories, skipped symbolic links and read errors. `--hash` also streams each file through SHA-256 and can take significant time. A nonzero exit code indicates an invalid root or an incomplete inventory. Put the output outside the scanned directory. The inventory is a starting point for an import coverage report: classification does not validate file contents, identify dependencies or claim that any file has been analyzed. It holds its output in memory and is not yet a resumable importer.

The wrapper does not yet implement `.chimera` or invoke ARC. ARC's experimental SQLite workspace stores evidence, including observations, relations and optionally complete input artifacts. It is not an implementation of the proposed `.chimera` boundary.

The file format, schema, versioning, index rebuilding, log retention, concurrency, portability, recovery and migration from the prototype are open design decisions. Neither original binary contents nor analysis results are assumed to belong inside `.chimera`; ARC representation and persistence are to be designed separately.

ARC Merge, ARC Query/Context, ARC Bridge, backend analysis and the common code representation are ARC concerns. A further core direction for Chimera is [recipes](docs/recipe-concept.md): transferable workflows that can preserve tools, agent knowledge and the provenance and limits of accumulated analysis. Recipes remain a concept; their format and execution are not implemented.

Run the inventory tests with `python -m unittest discover -s tests -v`. The inventory does not require the ARC package or external dependencies.

## License

MIT, see [LICENSE](LICENSE).
