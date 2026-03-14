import importlib.metadata as importlib_metadata

from .config import Config
from .note import Note, Notes

try:
    version = importlib_metadata.version("py-obsidianmd")
except importlib_metadata.PackageNotFoundError:
    version = "unknown"

_ = Config
_ = Note
_ = Notes
