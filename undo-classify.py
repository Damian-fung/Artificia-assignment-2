import os
import shutil

filenames = os.listdir('unclassified')

i = 0
n = len(filenames)

for filename in filenames:
    label = filename.split('_')[0]
    dest = os.path.join('downloaded', label, filename)
    src = os.path.join('unclassified', filename)
    shutil.move(src, dest)
    i = i + 1
    print(f'Moved {i} of {n} files', end='\r')