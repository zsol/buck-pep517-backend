#!/usr/bin/env python3
"""
Simple test script for the Buck PEP 517 build backend.
"""

import os
import tempfile
from pathlib import Path

# Import our backend functions
from buck_pep517_backend import (
    build_wheel,
    build_sdist,
    get_requires_for_build_wheel,
    get_requires_for_build_sdist,
    prepare_metadata_for_build_wheel,
)


def test_backend():
    """Test the basic functionality of the BuckBackend."""

    # Create a temporary directory for testing
    with tempfile.TemporaryDirectory() as temp_dir:
        temp_path = Path(temp_dir)

        # Create a mock wheel output directory
        wheel_dir = temp_path / "wheel_output"
        wheel_dir.mkdir()

        # Create a mock sdist output directory
        sdist_dir = temp_path / "sdist_output"
        sdist_dir.mkdir()

        print("Testing BuckBackend...")

        # Test build_wheel (this will likely fail since buck isn't available)
        try:
            wheel_name = build_wheel(str(wheel_dir))
            print(f"✓ build_wheel() returned: {wheel_name}")
        except Exception as e:
            print(f"✗ build_wheel() failed (expected): {e}")

        # Test build_sdist (this will likely fail since buck isn't available)
        try:
            sdist_name = build_sdist(str(sdist_dir))
            print(f"✓ build_sdist() returned: {sdist_name}")
        except Exception as e:
            print(f"✗ build_sdist() failed (expected): {e}")

        # Test get_requires_for_build_wheel
        requires_wheel = get_requires_for_build_wheel()
        print(f"✓ get_requires_for_build_wheel() returned: {requires_wheel}")

        # Test get_requires_for_build_sdist
        requires_sdist = get_requires_for_build_sdist()
        print(f"✓ get_requires_for_build_sdist() returned: {requires_sdist}")

        # Test prepare_metadata_for_build_wheel
        metadata_dir = temp_path / "metadata"
        metadata_dir.mkdir()
        metadata_name = prepare_metadata_for_build_wheel(str(metadata_dir))
        print(f"✓ prepare_metadata_for_build_wheel() returned: {metadata_name}")

        # Check if metadata file was created
        metadata_file = metadata_dir / metadata_name / "METADATA"
        if metadata_file.exists():
            print(f"✓ Metadata file created: {metadata_file}")
        else:
            print(f"✗ Metadata file not found: {metadata_file}")

        print("\nBackend test completed!")


if __name__ == "__main__":
    test_backend()
