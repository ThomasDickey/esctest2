"""Test indexed colors using XTREPORTSGR."""

import esccmd
import escio

from tests.sgr import SGRTests

class IndexedColorSGRTests(SGRTests):
  """Indexed colors are the 8 "ANSI" colors, the later aixterm 16, and the
  xterm 256.  The index is meaningless because it refers to a palette entry."""
  def __init__(self):
    SGRTests.__init__(self)

  def test_SGR_IndexedForeground(self):
    """Tests indexed foreground color support."""
    colors = [0, 7, 8, 15, 16, 87, 88, 255]
    for color in colors:
      param = self.indexedFG(color)
      esccmd.SGR(param)
      escio.Write("x")
    x = 1
    for color in colors:
      param = self.indexedFG(color)
      if color < 8:
        expect = [30 + color]
      elif color < 16:
        expect = [90 + color - 8]
      else:
        expect = [esccmd.SGR_FG_EXTEND, esccmd.SGR_EXTEND_INDEXED, color]
      self.checkPoint(expect, x, 1)
      x += 1

  def test_SGR_IndexedBackground(self):
    """Tests indexed foreground color support."""
    colors = [0, 7, 8, 15, 16, 87, 88, 255]
    for color in colors:
      param = self.indexedBG(color)
      esccmd.SGR(param)
      escio.Write("x")
    x = 1
    for color in colors:
      param = self.indexedBG(color)
      if color < 8:
        expect = [40 + color]
      elif color < 16:
        expect = [100 + color - 8]
      else:
        expect = [esccmd.SGR_BG_EXTEND, esccmd.SGR_EXTEND_INDEXED, color]
      self.checkPoint(expect, x, 1)
      x += 1
