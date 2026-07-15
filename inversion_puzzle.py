from typing import List
from PIL import Image, ImageChops
import os, sys, glob

class TilePuzzleSoln:
    def solve_puzzle(self, tiles_path: str) -> None:
        """
        Place the tiles in the correct order to reveal the number
        represented by the solved image.

        Args:
            tiles(List): List of random PNG images.

        Return:
            None
        """
        try:
            puzzles = glob.glob(tiles_path)
        except FileNotFoundError: # glob does not raise this.
            sys.stderr.write('No such directory\n')
            return
        if len(puzzles) < 1:
            print('No puzzle slides to rearrange')
            return
        tiles3 = puzzles[:]

        for r2 in puzzles: # iterates over a copy list.
            dfs, ref = [], {}
            im2 = Image.open(r2)
            tiles3.pop(tiles3.index(r2))
            im2 = Image.open(r2)
            for r3 in tiles3:
                im3 = Image.open(r3)
                dif = ImageChops.difference(im2, im3)
                if len(dfs) != 0:
                    if dfs[0] > dif:
                        dfs.insert(dfs.index(0, dif))
                        ref['im'] = r3
                    else:
                        dfs.append(dif)
                else:
                    ref.update({'im': r3})
                    dfs.append(dif)
            # im3(r3) in ref and r2 are alongside one another
            # in that specific direction.
        return
