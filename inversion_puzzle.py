from typing import List
from PIL import Image, ImageChops
import os, sys

class TilePuzzleSoln:
    def solve_puzzle(self, tiles: List) -> None:
        """
        Place the tiles in the correct order to reveal the number
        represented by the solved image.

        Args:
            tiles(List): List of random PNG images.

        Return:
            None
        """
        try:
            puzzles = os.listdir('nerd-alert/*.png')
        except FileNotFoundError:
            sys.stderr.write('No such directory')
            return
        if len(puzzles) < 1:
            print('No puzzle slides to rearrange')
            return
        tiles3 = tiles[:]

        for r2 in tiles: # iterates over a copy list.
            dfs, ref = [], {}
            im2 = Image.open(r2)
            tiles3.pop(tiles3.index(r2))
            im2 = Image.open(r2)
            for r3 in tiles3:
                im3 = Image.open(r3)
                dif = ImageChops.difference(im2, im3)
                if len(dfs) != 0:
                    if dfs[0] > dif:
                        dfs.insert(dfs.index(df), dif)
                        ref['im3'] = im3
                    else:
                        dfs.append(dif)
                else:
                    ref.update({'im3': im3})
                    dfs.append(dif)
            # im3(r3) and r2 are alongside one another
            # in that specific direction.
