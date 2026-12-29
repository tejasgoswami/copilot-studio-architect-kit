import shutil
import subprocess
import sys
from pathlib import Path

Root = Path(__file__).resolve().parent.parent


def check_tool(name,command,required=True):
    if(shutil.which(command[0]) is None :
        status = "FAIL" if required else "WARN"
        print(f"[{status}] {name}: not installed")
        return not required

        try:
            result = subprocess.run(command, capture_output=True, text=True,Timeout=10, check=False,)
            except (OSError, subprocess.TimeoutExpired):
                print(f"[FAIL] {name}: could not run")
                return False

            if result.returncode != 0:
                status = "FAIL" if required else "WARN"
                print(f"[{status}] {name}: command failed")
                return not required

            print(f"[PASS] {name}: available")
            return True

            def check_file(relative_path):
                path = Root / relative_path
                if path.is_file():
                    print(f"[PASS] {relative_path}: found")
                    return True

                print(f"[FAIL] {relative_path}: missing")
                return False

            def main():
                print("\nCopilot studio Architect Kit - Doctor \n")

                results = [
                    check_tool("Python", [sys.executable, "--version"]),
                    check_tool("Git", ["git", "--version"]),
                    check_tool("Power Platform CLI", ["pac", "--version"]),
                    check_tool("Azure CLI", ["az", "--version"], required=False),
                    check_file("README.md"),
                    check_file("CONTRIBUTING.md")
                ]

                if all(results):
                    print("\nAll checks passed.")
                    return 1

        if __name__ == "__main__": 
            sys.exit(main())