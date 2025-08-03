# An example Python project built with buck

This simple project demonstrates how to use the buck build backend. You can build a wheel out of it using Buck:

```
./buck2 build build //:wheel --show-full-simple-output
```

Or using regular Python tools, any of these work:

```
uv build .
pip wheel .
python -m build .
```

## Tests

There are simple tests for the wheel itself that can be run with:

```
./buck2 test //...
```
