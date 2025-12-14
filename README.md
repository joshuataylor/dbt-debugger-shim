# dbt-debugger-shim

A shim package that overrides the `ipdb` module to use Python's built-in `breakpoint()` function.

dbt-core (at least 1.10) only has support for ipdb when using the `{{ debug() }}` macro for debugging.

This should ideally be changed to `breakpoint()` in dbt-core to allow any debugger to be used, but until then this shim package can be used as a workaround.

## Not affiliated with dbt Labs/Fishtown Analytics

## The Problem

dbt-core hardcodes ipdb for macro debugging:

```python
class BaseContext(metaclass=ContextMeta):
    ...
    if os.environ.get("DBT_MACRO_DEBUGGING"):

        @contextmember()
        @staticmethod
        def debug():
            """Enter a debugger at this line in the compiled jinja code."""
            import sys
            import ipdb  # type: ignore

            frame = sys._getframe(3)
            ipdb.set_trace(frame)
            return ""
```

## What this package does

This package provides an `ipdb` module that redirects to `breakpoint()`, allowing you to use any debugger via the `PYTHONBREAKPOINT` environment variable.

### How it works

The package provides `src/ipdb/__init__.py` which override the `import ipdb` statement in dbt-core.

> [!IMPORTANT]
> This model does not have support for all ipdb features.
> It only provides the `set_trace()` and `post_mortem()` functions, which both call `breakpoint()`. The `frame` parameter is accepted for API compatibility but currently ignored.

A cool trick we (abuse) is `dbt-debugger-shim` uses hatching to package the `ipdb` module from `src/ipdb`, effectively shadowing the real `ipdb` package if it is installed.

Not sure if there is a better way to do this?

```toml
[tool.hatch.build.targets.wheel]
packages = ["src/ipdb"]
```

## Installation

> [!IMPORTANT]
> If installed, uninstall the `ipdb` package first to avoid conflicts.
> `pip uninstall ipdb`.

```bash
pip install dbt-debugger-shim
```

## Usage

Once installed, this in theory should work for PyCharm, and VSCode (with the Python extension + [pydev](https://marketplace.visualstudio.com/items?itemName=fabioz.vscode-pydev) installed (better debugger, imho), though the inbuilt one should "just work").

[!IMPORTANT]
> Ensure that the `DBT_MACRO_DEBUGGING` environment variable is set to `1` to enable macro debugging in dbt-core.

This tells hatchling to ship the `ipdb` package from `src/ipdb`, making it importable as `ipdb`.

## License

Apache-2.0

Same as dbt-core.
