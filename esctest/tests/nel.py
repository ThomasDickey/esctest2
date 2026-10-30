from esc import empty, S7C1T, S8C1T
import escargs
import esccmd
import escio
import margins
from escutil import AssertEQ
from escutil import AssertScreenCharsInRectEqual
from escutil import GetCursorPosition
from escutil import GetScreenSize
from escutil import optionRequired
from escutil import vtLevel
from esctypes import Point, Rect

class NELTests():
  """According to DEC 070, NEL has the same effect as LF with New Line Mode
  (LNM) enabled.  See sm.py for related tests."""

  @classmethod
  def test_NEL_Basic(cls):
    """Next Line moves the cursor down one line and to the start of the next line."""
    esccmd.CUP(Point(5, 3))
    esccmd.NEL()
    position = GetCursorPosition()
    AssertEQ(position.x(), 1)
    AssertEQ(position.y(), 4)

  @classmethod
  @vtLevel(4)
  def test_NEL_Scrolls(cls):
    """Next Line scrolls when it hits the bottom."""
    height = GetScreenSize().height()

    # Put a and b on the last two lines.
    esccmd.CUP(Point(2, height - 1))
    escio.Write("a")
    esccmd.CUP(Point(2, height))
    escio.Write("b")

    # Move to penultimate line.
    esccmd.CUP(Point(2, height - 1))

    # Move down, ensure no scroll yet.
    esccmd.NEL()
    AssertEQ(GetCursorPosition(), Point(1, height))
    AssertScreenCharsInRectEqual(Rect(2, height - 2, 2, height), [empty(), "a", "b"])

    # Move down, ensure scroll.
    esccmd.NEL()
    AssertEQ(GetCursorPosition(), Point(1, height))
    AssertScreenCharsInRectEqual(Rect(2, height - 2, 2, height), ["a", "b", empty()])

  @classmethod
  @vtLevel(4)
  def test_NEL_ScrollsInTopBottomRegionStartingAbove(cls):
    """Next Line scrolls when it hits the bottom region (starting above top)."""
    esccmd.DECSTBM(4, 5)
    esccmd.CUP(Point(2, 5))
    escio.Write("x")

    esccmd.CUP(Point(2, 3))
    esccmd.NEL()  # To 4
    esccmd.NEL()  # To 5
    esccmd.NEL()  # Stay at 5 and scroll x up one line
    AssertEQ(GetCursorPosition(), Point(1, 5))
    AssertScreenCharsInRectEqual(Rect(2, 4, 2, 5), ["x", empty()])

  @classmethod
  @vtLevel(4)
  def test_NEL_ScrollsInTopBottomRegionStartingWithin(cls):
    """Next Line scrolls when it hits the bottom region (starting within region)."""
    esccmd.DECSTBM(4, 5)
    esccmd.CUP(Point(2, 5))
    escio.Write("x")

    esccmd.CUP(Point(2, 4))
    esccmd.NEL()  # To 5
    esccmd.NEL()  # Stay at 5 and scroll x up one line
    AssertEQ(GetCursorPosition(), Point(1, 5))
    AssertScreenCharsInRectEqual(Rect(2, 4, 2, 5), ["x", empty()])

  @classmethod
  @vtLevel(4)
  def test_NEL_MovesDoesNotScrollOutsideLeftRight(cls):
    """Cursor moves down but won't scroll when outside left-right region."""
    top = 2
    left = 2
    right = 5
    bottom = 5
    bounds = Rect(left, top, right, bottom)
    esccmd.DECSTBM(top, bottom)
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(left, right)

    esccmd.CUP(Point(left + 1, bottom))
    escio.Write("x")

    # Try to move past bottom margin but to the right of the left-right region
    start = Point(right + 1, bottom)
    esccmd.CUP(start)
    esccmd.NEL()
    if (escargs.args.xterm_margin_opts & 2):
      start = Point(1, bottom)
    # Cursor won't pass bottom or scroll.
    col = margins.lr_with_cr(start, bounds)
    AssertEQ(GetCursorPosition(), Point(col, bottom))
    AssertScreenCharsInRectEqual(Rect(left + 1, bottom, left + 1, bottom), ["x"])

    # Cursor can move down a line without scrolling.
    start = Point(right + 1, bottom - 1)
    esccmd.CUP(start)
    esccmd.NEL()
    if (escargs.args.xterm_margin_opts & 2):
      start = Point(1, bottom - 1)
    col = margins.lr_with_cr(start, bounds)
    AssertEQ(GetCursorPosition(), Point(col, bottom))

    # Try to move past the bottom of the screen but to the right of the left-right region
    height = GetScreenSize().height()
    start = Point(right + 1, height)
    esccmd.CUP(start)
    esccmd.NEL()
    if (escargs.args.xterm_margin_opts & 2):
      start = Point(1, height)
    col = margins.lr_with_cr(start, bounds)
    AssertEQ(GetCursorPosition(), Point(col, height))

    # Try to move past bottom margin but to the left of the left-right region
    esccmd.CUP(Point(1, bottom))
    esccmd.NEL()
    AssertEQ(GetCursorPosition(), Point(1, bottom))

    # Try to move past the bottom of the screen but to the left of the left-right region
    height = GetScreenSize().height()
    start = Point(1, height)
    esccmd.CUP(start)
    esccmd.NEL()
    AssertEQ(GetCursorPosition(), start)

  @classmethod
  @vtLevel(4)
  def test_NEL_StopsAtBottomLineWhenBegunBelowScrollRegion(cls):
    """When the cursor starts below the scroll region, Next Line moves it down to the
    bottom of the screen but won't scroll."""
    # Set a scroll region. This must be done first because DECSTBM moves the cursor to the origin.
    esccmd.DECSTBM(4, 5)

    # Position the cursor below the scroll region
    esccmd.CUP(Point(1, 6))
    escio.Write("x")

    # Move it down by a lot
    height = GetScreenSize().height()
    for _ in range(height):
      esccmd.NEL()

    # Ensure it stopped at the bottom of the screen
    AssertEQ(GetCursorPosition(), Point(1, height))

    # Ensure no scroll
    AssertScreenCharsInRectEqual(Rect(1, 6, 1, 6), ["x"])

  @classmethod
  @optionRequired(terminal="xterm", option=escargs.DISABLE_WIDE_CHARS, allowPassWithoutOption=escargs.ALLOW_C2_CONTROLS)
  @optionRequired(terminal="iTerm2", option=escargs.DISABLE_WIDE_CHARS)
  @optionRequired(terminal="iTerm2beta", option=escargs.DISABLE_WIDE_CHARS)
  def test_NEL_8bit(cls):
    esccmd.CUP(Point(5, 3))

    escio.use8BitControls = True
    escio.Write(S8C1T)
    esccmd.NEL()
    escio.Write(S7C1T)
    escio.use8BitControls = False

    position = GetCursorPosition()
    AssertEQ(position.x(), 1)
    AssertEQ(position.y(), 4)
