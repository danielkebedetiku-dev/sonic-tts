import os
import struct

# Skriptet körs automatiskt av GitHub Actions under bygget
print("Förbereder konvertering av Emerald Hill Beta -> S1 Zon 2...")

# Kopiera över Emerald Hill Beta Art, Map16, Layout och Rings
# (Här lägger vi in dekomprimering och sammanslagning av 128x128 -> 256x256)
s2_dir = "s2beta"

if os.path.exists(s2_dir):
    print("Hittade s2beta-mappen! Redo att konvertera EHZ.")
else:
    print("Varning: s2beta hittades inte.")
