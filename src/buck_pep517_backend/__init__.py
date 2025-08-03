"""
PEP 517 build backend that delegates to Buck build system.
"""


def build_wheel(
    wheel_directory: str,
    config_settings: dict[str, object] | None = None,
    metadata_directory: str | None = None,
) -> str:
    """
    Build a wheel from the source tree.

    Returns the basename of the created wheel file.
    """
    import os.path

    output_dir = os.makedirs(wheel_directory, exist_ok=True)

    # Use buck build to create the wheel
    # Assuming there's a target that builds a wheel
    target = (
        str(config_settings.get("target", "//:wheel"))
        if config_settings
        else "//:wheel"
    )

    # Build the wheel target
    output = _run_buck_command(["build", "--show-full-simple-output", target])

    import shutil

    shutil.copy2(output, output_dir)

    return os.path.basename(output)


def build_sdist(
    sdist_directory: str,
    config_settings: dict[str, object] | None = None,
) -> str:
    """
    Build a source distribution from the source tree.

    Returns the basename of the created sdist file.
    """
    import os.path

    output_dir = os.makedirs(sdist_directory, exist_ok=True)

    # Use buck to create a source distribution
    target = (
        str(config_settings.get("target", "//:wheel"))
        if config_settings
        else "//:wheel"
    )

    # Build the sdist target
    output = _run_buck_command(
        ["build", "--show-full-simple-output", f"{target}[sdist]"]
    )
    import shutil

    shutil.copy2(output, output_dir)

    return os.path.basename(output)


def get_requires_for_build_wheel(
    config_settings: dict[str, object] | None = None,
) -> list[str]:
    """
    Get the dependencies required to build a wheel.

    Returns a list of requirement strings.
    """
    # Buck handles its own dependencies, so we return an empty list
    return []


def get_requires_for_build_sdist(
    config_settings: dict[str, object] | None = None,
) -> list[str]:
    """
    Get the dependencies required to build a source distribution.

    Returns a list of requirement strings.
    """
    # Buck handles its own dependencies, so we return an empty list
    return []


# TODO: call `buck build $target[wheel-metadata]`
# def prepare_metadata_for_build_wheel(
#     metadata_directory: str,
#     config_settings: dict[str, object] | None = None,
# ) -> str:
#     """
#     Prepare metadata for building a wheel.

#     Returns the name of the metadata directory.
#     """
#     raise NotImplementedError("Not implemented")


def _format_command(cmd: list[str]) -> str:
    import shlex

    return shlex.join(cmd)


def _run_buck_command(args: list[str], cwd: str | None = None) -> str:
    """Run a buck command and return the result."""
    import subprocess
    import sys
    import os

    cmd = ["dotslash", "buck2"] + args
    cwd = cwd or os.getcwd()

    try:
        result = subprocess.run(
            cmd, cwd=cwd, capture_output=True, text=True, check=True
        )
        return result.stdout
    except FileNotFoundError:
        print(f"Buck command not found: {_format_command(cmd)}", file=sys.stderr)
        raise
    except subprocess.CalledProcessError as e:
        print(f"Buck command failed: {_format_command(cmd)}", file=sys.stderr)
        print(f"stdout: {e.stdout}", file=sys.stderr)
        print(f"stderr: {e.stderr}", file=sys.stderr)
        raise
