# Buck PEP 517 Build Backend

A Python build backend that delegates to the [Buck build system](https://buck.build/) for building Python packages.

## Overview

This package implements the [PEP 517](https://peps.python.org/pep-0517/) build backend interface, allowing Python packaging tools like `pip` to build packages using Buck instead of traditional Python build systems like setuptools.

## Installation

```bash
pip install buck-pep517-backend
```

## Usage

### Basic Setup

To use this backend in your project, add the following to your `pyproject.toml`:

```toml
[build-system]
requires = []
build-backend = "buck_pep517_backend"
```

### Buck Configuration

You'll need to set up Buck targets for building wheels and source distributions. Here's an example `BUCK` file:

```python
# BUCK
load("@rules_python//python:defs.bzl", "python_wheel")

python_wheel(
    name = "wheel",
    srcs = glob(["src/**/*.py"]),
    setup_py = "setup.py",
    visibility = ["PUBLIC"],
)

# For source distributions, you might need a custom rule
# or use buck's built-in packaging capabilities
```

### Building

Once configured, you can build your package using standard Python packaging tools:

```bash
# Build a wheel
pip wheel .

# Build a source distribution
pip build --sdist .

# Install the package
pip install .
```

### Configuration

You can customize the Buck targets used by passing configuration settings:

```bash
pip wheel . --config-settings wheel_target="//:my_wheel_target"
pip build --sdist . --config-settings sdist_target="//:my_sdist_target"
```

## Implementation Details

The backend implements all required PEP 517 hooks:

### Mandatory Hooks

- `build_wheel()`: Builds a wheel using `buck build`
- `build_sdist()`: Builds a source distribution using `buck build`

### Optional Hooks

- `get_requires_for_build_wheel()`: Returns empty list (Buck handles dependencies)
- `get_requires_for_build_sdist()`: Returns empty list (Buck handles dependencies)
- `prepare_metadata_for_build_wheel()`: Creates basic metadata

## Error Handling

The backend includes fallback mechanisms:

1. If Buck is not available, it creates placeholder files
2. If Buck build fails, it creates fallback wheel/sdist files
3. All errors are logged to stderr for debugging

## Development

To develop this backend:

```bash
# Install in development mode
pip install -e .

# Run tests (if any)
python -m pytest

# Build the package
pip build .
```

## Limitations

- This is a basic implementation that creates placeholder files
- In a production environment, you'd need to integrate with Buck's actual output
- The backend assumes Buck targets named `//:wheel` and `//:sdist` by default
- Error handling is basic and may need enhancement for production use

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is licensed under the MIT License.
