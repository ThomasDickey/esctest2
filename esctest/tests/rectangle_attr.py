"""These are utility functions for DEC rectangle operations."""

from esc import CR, LF
import esccmd
import escio
from escutil import AssertEQ
from escutil import AssertCharHasSGR
from escutil import AssertRectMatchesSGRParams
from escutil import GetCursorPosition
from escutil import GetScreenSize
from escutil import vtLevel
from esctypes import Point, Rect, CellStream

class RectangleAttrTests():
  """These functions support tests for DECRARA and DECCARA."""

  def __init__(self, decsace):
    self._decsace = decsace

  # override this!
  @classmethod
  def compute_unchanged(cls, _attr, _changes):
    return [[], []]

  # override this!
  @classmethod
  def compute_changes(cls, _attr, _changes):
    return [[], []]

  def decsace(self):
    return self._decsace

  def data(self, width=8, height=8):
    return ["a" * width] * height

  def datarect(self):
    return Rect(1, 1, 8, 8)

  def changerect(self, left, top, right, bottom):
    if self._decsace == 2:
      return Rect(left, top, right, bottom)
    return CellStream(self.datarect(), left, top, right, bottom)

  def prepare(self):
    esccmd.CUP(Point(1, 1))
    for line in self.data():
      escio.Write(line + CR + LF)

  def change(self, top=None, left=None, bottom=None, right=None, sgr=None):
    """Subclasses should override this to do the appropriate change action."""

  @vtLevel(4)
  def changeRectangle_basic(self):
    attr = esccmd.SGR(esccmd.SGR_BOLD)
    self.prepare()
    esccmd.SGR()

    attrchange = [esccmd.SGR_UNDERLINE, esccmd.SGR_RESET_BOLD]
    self.change(top=5,
                left=5,
                bottom=7,
                right=7,
                sgr=attrchange)

    # No character changes should occur
    AssertRectMatchesSGRParams(self.datarect(),
                               self.changerect(5, 5, 7, 7),
                               self.compute_unchanged(attr, attrchange),
                               self.compute_changes(attr, attrchange))

  @vtLevel(4)
  def changeRectangle_supportedAttributes(self):
    """ According to DEC 070, the supported attributes
    are bold, underline, blink and inverse.
    """

    attr = esccmd.SGR(esccmd.SGR_RESET)
    self.prepare()
    esccmd.SGR()

    attrchange = [esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE, esccmd.SGR_BLINK, esccmd.SGR_INVERSE]
    self.change(top=5,
                left=5,
                bottom=7,
                right=7,
                sgr=attrchange)

    # No character changes should occur
    AssertRectMatchesSGRParams(self.datarect(),
                               self.changerect(5, 5, 7, 7),
                               self.compute_unchanged(attr, attrchange),
                               self.compute_changes(attr, attrchange))

  @vtLevel(4)
  def changeRectangle_attributeSetAndReset(self):
    """Use both SGR set and reset for the each attribute in the change."""

    attr = esccmd.SGR(esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE)
    self.prepare()
    esccmd.SGR()

    attrchange = [esccmd.SGR_BOLD, esccmd.SGR_RESET_BOLD]
    self.change(top=5,
                left=5,
                bottom=7,
                right=7,
                sgr=attrchange)

    # No character changes should occur
    AssertRectMatchesSGRParams(self.datarect(),
                               self.changerect(5, 5, 7, 7),
                               self.compute_unchanged(attr, attrchange),
                               self.compute_changes(attr, attrchange))

  @vtLevel(4)
  def changeRectangle_invalidRectDoesNothing(self):
    attr = esccmd.SGR(esccmd.SGR_RESET)
    self.prepare()
    esccmd.SGR()

    attrchange = [esccmd.SGR_BOLD]
    self.change(top=5,
                left=5,
                bottom=4,
                right=4,
                sgr=attrchange)
    AssertRectMatchesSGRParams(self.datarect(),
                               Rect(),
                               self.compute_unchanged(attr, attrchange),
                               self.compute_changes(attr, attrchange))

  @vtLevel(4)
  def changeRectangle_defaultArgs(self):
    """Write a digit at each corner, run change with default rect args, and
    verify that the corners attrs are replaced with the specified SGR."""
    size = GetScreenSize()
    points = [Point(1, 1),
              Point(size.width(), 1),
              Point(size.width(), size.height()),
              Point(1, size.height())]

    attr = esccmd.SGR(esccmd.SGR_BOLD)

    n = 1
    for point in points:
      esccmd.CUP(point)
      escio.Write(str(n))
      n += 1

    esccmd.SGR()

    attrchange = [esccmd.SGR_UNDERLINE, esccmd.SGR_RESET_BOLD]
    self.change(sgr=attrchange)

    required, disallowed = self.compute_changes(attr, attrchange)
    for point in points:
      AssertCharHasSGR(point, required, disallowed)


  @vtLevel(4)
  def changeRectangle_SGRZeroResets(self):
    """Write a digit at each corner, run change with SGR 0 parameter
    and default rectangle args, and verify that the corners are reset."""
    size = GetScreenSize()
    points = [Point(1, 1),
              Point(size.width(), 1),
              Point(size.width(), size.height()),
              Point(1, size.height())]

    attr = esccmd.SGR(esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE)

    n = 1
    for point in points:
      esccmd.CUP(point)
      escio.Write(str(n))
      n += 1

    esccmd.SGR()

    attrchange = [esccmd.SGR_RESET]
    self.change(sgr=attrchange)

    required, disallowed = self.compute_changes(attr, attrchange)
    for point in points:
      AssertCharHasSGR(point, required, disallowed)

  @vtLevel(4)
  def changeRectangle_respectsOriginMode(self):
    attr = esccmd.SGR(esccmd.SGR_RESET)
    self.prepare()
    esccmd.SGR()

    # Set margins starting at 2 and 2
    _margins = esccmd.set_all_margins(2, 2, 9, 9)
    esccmd.enable_dec_mode(esccmd.DECOM, True)

    # Change from 1,1 to 3,3 - with origin mode, that's 2,2 to 4,4
    attrchange = [esccmd.SGR_BOLD]
    self.change(top=1,
                left=1,
                bottom=3,
                right=3,
                sgr=attrchange)

    esccmd.reset_all_margins()
    esccmd.enable_dec_mode(esccmd.DECOM, False)

    AssertRectMatchesSGRParams(self.datarect(),
                               self.changerect(2, 2, 4, 4),
                               self.compute_unchanged(attr, attrchange),
                               self.compute_changes(attr, attrchange))

  @vtLevel(4)
  def changeRectangle_overlyLargeSourceClippedToScreenSize(self):
    size = GetScreenSize()

    attr = esccmd.SGR(esccmd.SGR_RESET)

    # Put ab, cd in the bottom right
    esccmd.CUP(Point(size.width() - 1, size.height() - 1))
    escio.Write("ab")
    esccmd.CUP(Point(size.width() - 1, size.height()))
    escio.Write("cd")

    esccmd.SGR()

    # Change a 2x2 block starting at the d.
    attrchange = [esccmd.SGR_BOLD]
    self.change(top=size.height(),
                left=size.width(),
                bottom=size.height() + 10,
                right=size.width() + 10,
                sgr=attrchange)
    AssertRectMatchesSGRParams(Rect(size.width() - 1,
                                    size.height() - 1,
                                    size.width(),
                                    size.height()),
                               Rect(size.width(),
                                    size.height(),
                                    size.width(),
                                    size.height()),
                               self.compute_unchanged(attr, attrchange),
                               self.compute_changes(attr, attrchange))

  @vtLevel(4)
  def changeRectangle_cursorDoesNotMove(self):
    # Make sure something is on screen (so the test is more deterministic)
    _attr = esccmd.SGR(esccmd.SGR_RESET)
    self.prepare()
    esccmd.SGR()

    # Place the cursor
    position = Point(3, 4)
    esccmd.CUP(position)

    # Change a block
    attrchange = [esccmd.SGR_BOLD]
    self.change(top=2,
                left=2,
                bottom=4,
                right=4,
                sgr=attrchange)

    # Make sure the cursor is where we left it.
    AssertEQ(GetCursorPosition(), position)

  @vtLevel(4)
  def changeRectangle_ignoresMargins(self):
    attr = esccmd.SGR(esccmd.SGR_RESET)
    self.prepare()
    esccmd.SGR()

    _margins = esccmd.set_all_margins(3, 3, 6, 6)

    attrchange = [esccmd.SGR_BOLD]
    self.change(top=5,
                left=5,
                bottom=7,
                right=7,
                sgr=attrchange)

    esccmd.reset_all_margins()

    # Did it ignore the margins?
    AssertRectMatchesSGRParams(self.datarect(),
                               self.changerect(5, 5, 7, 7),
                               self.compute_unchanged(attr, attrchange),
                               self.compute_changes(attr, attrchange))

  @vtLevel(4)
  def changeRectangle_outsideMarginsInOriginMode(self):
    """Check that a change completely outside the margins has no effect."""
    attr = esccmd.SGR(esccmd.SGR_RESET)
    self.prepare()
    esccmd.SGR()

    _margins = esccmd.set_all_margins(2, 2, 5, 5)
    esccmd.enable_dec_mode(esccmd.DECOM, True)

    # Change from 5,5 to 8,8 - with origin mode, that's 6,6 to 9,9
    attrchange = [esccmd.SGR_BOLD]
    self.change(top=5,
                left=5,
                bottom=8,
                right=8,
                sgr=attrchange)

    esccmd.reset_all_margins()
    esccmd.enable_dec_mode(esccmd.DECOM, False)

    AssertRectMatchesSGRParams(self.datarect(),
                               self.changerect(5, 5, 5, 5),
                               self.compute_unchanged(attr, attrchange),
                               self.compute_changes(attr, attrchange))

  @vtLevel(4)
  def changeRectangle_unoccupiedCells(self):
    """DEC STD 070 refers to cells which have been erased as "unoccupied",
    since they do not contain a character.  DECCARA and DECRARA treat
    unoccupied cells differently according to the DECSACE setting:
    - in rectangle mode (DECSACE 2), all cells within the rect are affected
    - in stream mode (DECSACE 1), erased cells are not affected.
    See DECSACE in DEC STD 070, page 5-117."""
    _attr = esccmd.SGR(esccmd.SGR_RESET)
    self.prepare()
    esccmd.SGR()

    attrchange = [esccmd.SGR_INVERSE, esccmd.SGR_UNDERLINE]
    self.change(top=5,
                left=5,
                bottom=12,
                right=12,
                sgr=attrchange)

    if self.decsace() == 2:
      AssertRectMatchesSGRParams(Rect(5, 5, 12, 12),
                                 Rect(5, 5, 12, 12),
                                 [[], []],
                                 [attrchange, []])
    else:
      AssertRectMatchesSGRParams(Rect(5, 5, 12, 12),
                                 Rect(5, 5, 8, 8),
                                 [[], []],
                                 [attrchange, []])
