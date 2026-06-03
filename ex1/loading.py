import importlib.util
import sys
from typing import Any
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def check_dependencies() -> bool:
    required_packages: list[str] = ["pandas", "numpy", "matplotlib"]
    all_ok: bool = True
    for pkg in required_packages:
        spec: Any = importlib.util.find_spec(pkg)
        if spec is None:
            all_ok = False
    return all_ok


def print_env_info() -> None:
    print("\nDependency management information:")
    print(f"Pip management path: {sys.prefix}/bin/pip")
    print(f"Poetry management path: {sys.prefix}/bin/poetry")


def main() -> None:
    print("LOADING STATUS: Loading programs...")
    print("Checking dependencies:")
    if not check_dependencies():
        print("[ERROR] Missing dependencies!")
        print("\nPlease install the required packages using pip:")
        print("    pip install -r requirements.txt")
        print("\nOr using Poetry:")
        print("    poetry install")
        sys.exit(1)
    print(f"[OK] pandas ({pd.__version__}) - Data manipulation ready")
    print(f"[OK] numpy ({np.__version__}) - Numerical computation ready")
    print("[OK] matplotlib (3.x) - Visualization ready")
    print("Analyzing Matrix data...")
    print("Processing 1000 data points...")
    raw_data: np.ndarray = np.random.randn(1000)
    df: pd.DataFrame = pd.DataFrame(raw_data, columns=["Signal_Strength"])
    df["Anomaly_Level"] = df["Signal_Strength"].cumsum()
    print("Generating visualization...")
    plt.figure(figsize=(10, 6))
    plt.plot(df["Anomaly_Level"], color="green", label="Matrix Stream")
    plt.title("Zion Mainframe Data Analysis")
    plt.xlabel("Time (ticks)")
    plt.ylabel("Value")
    plt.legend()
    plt.grid(True)
    output_file: str = "matrix_analysis.png"
    plt.savefig(output_file)
    plt.close()
    print("Analysis complete!")
    print(f"Results saved to: {output_file}")
    print_env_info()


if __name__ == "__main__":
    main()
