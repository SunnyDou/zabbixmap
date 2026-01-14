#!/usr/bin/env python
import os
import shutil
import tempfile
from app.models import basedir, showvalues
from config import Config


if __name__ == "__main__":
    # Create a temporary file
    with tempfile.NamedTemporaryFile(delete=False, suffix=".json") as tmp_file:
        datadir = tmp_file.name

    try:
        showvalues(datadir)
        # Ensure the target directory exists
        target_dir = os.path.dirname(basedir)
        if not os.path.exists(target_dir):
            os.makedirs(target_dir)

        shutil.move(datadir, basedir)
        print(f"Data refreshed and saved to {basedir}")
    except Exception as e:
        print(f"Error refreshing data: {e}")
        if os.path.exists(datadir):
            os.remove(datadir)
