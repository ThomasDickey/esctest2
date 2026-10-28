import esccmd
import margins
from escutil import AssertEQ, GetCursorPosition, GetScreenSize, vtLevel
from esctypes import Point, Rect

class CNLTests():

  @classmethod
  def test_CNL_DefaultParam(cls):
    """CNL moves the cursor down 1 with no parameter given."""
    esccmd.CUP(Point(5, 3))
    esccmd.CNL()
    position = GetCursorPosition()
    AssertEQ(position.x(), 1)
    AssertEQ(position.y(), 4)

  @classmethod
  def test_CNL_ExplicitParam(cls):
    """CNL moves the cursor down by the passed-in number of lines."""
    esccmd.CUP(Point(6, 3))
    esccmd.CNL(2)
    position = GetCursorPosition()
    AssertEQ(position.x(), 1)
    AssertEQ(position.y(), 5)

  @classmethod
  def test_CNL_StopsAtBottomLine(cls):
    """CNL moves the cursor down, stopping at the last line."""
    esccmd.CUP(Point(6, 3))
    height = GetScreenSize().height()
    esccmd.CNL(height)
    position = GetCursorPosition()
    AssertEQ(position.x(), 1)
    AssertEQ(position.y(), height)

  @classmethod
  @vtLevel(4)
  def test_CNL_StopsAtBottomLineWhenBegunBelowScrollRegion(cls):
    """When the cursor starts below the scroll region, CNL moves it down to the
    bottom of the screen."""
    top = 4
    left = 5
    right = 10
    bottom = 5
    bounds = Rect(left, top, right, bottom)
    # Set a scroll region. This must be done first because DECSTBM moves the cursor to the origin.
    esccmd.DECSTBM(top, bottom)
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(left, right)

    # Position the cursor below the scroll region
    start = Point(left + 2, bottom + 1)
    esccmd.CUP(start)

    # Move it down by a lot
    height = GetScreenSize().height()
    esccmd.CNL(height)

    # Ensure it stopped at the bottom of the screen
    position = GetCursorPosition()
    col = margins.lr_with_cr(start, bounds)
    AssertEQ(position.y(), height)
    AssertEQ(position.x(), col)

  @classmethod
  @vtLevel(4)
  def test_CNL_StopsAtBottomMarginInScrollRegion(cls):
    """When the cursor starts within the scroll region, CNL moves it down to the
    bottom margin but no farther."""
    top = 2
    left = 5
    right = 10
    bottom = 4
    bounds = Rect(left, top, right, bottom)
    # Set a scroll region. This must be done first because DECSTBM moves the cursor to the origin.
    esccmd.DECSTBM(top, bottom)
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(left, right)

    # Position the cursor within the scroll region
    start = Point(left + 2, top + 1)
    esccmd.CUP(start)

    # Move it down by more than the height of the scroll region
    esccmd.CNL(99)

    # Ensure it stopped at the bottom of the scroll region.
    position = GetCursorPosition()
    col = margins.lr_with_cr(start, bounds)
    AssertEQ(position.y(), bottom)
    AssertEQ(position.x(), col)
