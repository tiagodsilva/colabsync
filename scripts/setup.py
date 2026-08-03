import os
import pathlib
import shutil
import sys
import tarfile
import tomllib


def create_and_erase(pathname):
    path = pathlib.Path(pathname)
    shutil.rmtree(path, ignore_errors=True)
    path.mkdir(parents=True)
    return path


root = pathlib.Path("/content")

# Create a staging path to fetch the repository
staging = create_and_erase(root.joinpath("_staging"))
tarfile.open(root.joinpath("repo.tgz")).extractall(staging, filter="data")


# Get project's name from pyproject.toml
name = tomllib.loads(staging.joinpath("pyproject.toml").read_text())
name = name["project"]["name"]

# Extract the repository to /content/{name}
t = create_and_erase(root.joinpath(f"{name}"))
tarfile.open(root.joinpath("repo.tgz")).extractall(t, filter="data")
print("ok", sum(1 for _ in t.rglob("*") if _.is_file()), "files")

# Include /content/{name} in the Python path
os.chdir(f"{root}/{name}")
sys.path.insert(0, f"{root}/{name}/src")
