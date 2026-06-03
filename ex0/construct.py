import os
import site
import sys


def is_outside_matrix() -> bool:
    return sys.prefix == sys.base_prefix


def display_matrix_status() -> None:
    """Display environment details based on whether it is isolated or not."""
    if is_outside_matrix():
        print("MATRIX STATUS: You're still plugged in")
        print(f"Current Python: {sys.executable}")
        print("Virtual Environment: None detected")
        print("WARNING: You're in the global environment!")
        print("\nTo enter the construct, run:")
        print("python -m venv matrix_env")
        print("source matrix_env/bin/activate # On Unix")
        print(r"matrix_env\Scripts\activate # On Windows")
    else:
        env_name = os.path.basename(sys.prefix)
        packages_path = site.getsitepackages()[0]

        print("MATRIX STATUS: Welcome to the construct")
        print(f"Current Python: {sys.executable}")
        print(f"Virtual Environment: {env_name}")
        print(f"Environment Path: {sys.prefix}")
        print(f"Package Installation Path: {packages_path}")
        print("SUCCESS: You're in an isolated environment!")


if __name__ == "__main__":
    display_matrix_status()
