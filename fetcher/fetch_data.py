import sys
from pathlib import Path

# Absolute path instead of relative
root_pth = str(Path(__file__).parent.parent)
if root_pth not in sys.path:
    sys.path.append(root_pth)

import Database.sql_functions as sq

print("from fetch")
