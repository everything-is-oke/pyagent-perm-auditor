# pyagent-perm-auditor

> File permission auditor that detects overly permissive files, SUID binaries, and sensitive data exposure risks

## Installation

```bash
pip install pyagent-perm-auditor
```

Or run directly:

```bash
python -m perm_auditor.cli target/
```

## Quick Start

```python
from perm_auditor import PermAuditor

tool = PermAuditor()
result = tool.analyze("path/to/target")
print(tool.report())
```

## CLI Usage

```bash
# Basic analysis
perm-auditor ./src/

# JSON output
perm-auditor ./src/ --format json

# Verbose mode with output file
perm-auditor ./src/ --verbose --output report.md --format markdown

# Limit findings
perm-auditor ./src/ --max-items 50
```

## Features

- **AI-Powered Analysis**: Uses intelligent pattern recognition to detect issues
- **Multiple Output Formats**: Text, JSON, and Markdown reporting
- **CLI & Library**: Use as command-line tool or import as Python library
- **Configurable**: Customize behavior through config dict or CLI args
- **Extensible**: Override `_process` and `_analyze_file` for custom logic

## API Reference

### `PermAuditor(config=None)`

Main class for perm-auditor operations.

**Parameters:**
- `config` (dict, optional): Configuration options
  - `verbose` (bool): Enable verbose logging
  - `output_format` (str): Default output format (text|json|markdown)
  - `max_items` (int): Maximum findings to collect
  - `timeout` (int): Operation timeout in seconds

### `analyze(target, **kwargs)`

Run analysis on target file or directory.

**Returns:** `Dict[str, Any]` with findings, summary, and metadata.

### `report(output_format=None)`

Generate report from collected results.

## License

MIT License - Part of [PyAgent](https://github.com/everything-is-oke/pyagent-perm-auditor)

## Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request
