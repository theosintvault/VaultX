"""VaultX query and lookup utilities."""

import pathlib
import json

__version__ = "1.0.1"
__author__ = "Nicole Hurey"

# Load counts from the bundled lookup files.
def get_vector_counts():
    """Count entries in the bundled lookup files."""
    data_path = pathlib.Path(__file__).parent / "data"
    counts = {}
    for filename in ["usernames.json", "emails.json", "phones.json", "domains.json"]:
        file_path = data_path / filename
        if file_path.exists():
            with open(file_path, 'r') as f:
                counts[filename.split('.')[0]] = len(json.load(f))
    return counts

# Make the counts available when the package is imported.
VECTOR_STATS = get_vector_counts()
