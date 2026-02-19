import os
import shutil
from pathlib import Path

shutil.move('curso.txt', Path(Path.home(), 'Desktop'))