"""These are related tests for DECSET/DECAWM."""

from esc import TAB, empty
from esctypes import Point, Rect
from escutil import AssertEQ
from escutil import AssertScreenCharsInRectEqual
from escutil import GetCursorPosition
from escutil import GetScreenSize
from escutil import vtLevel
import esccmd
import escio

class DECSET_DECAWM_Tests():
  """These are basic tests of DECAWM (autowrap mode)."""

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECAWM(cls):
    """Auto-wrap mode."""
    size = GetScreenSize()
    esccmd.CUP(Point(size.width() - 1, 1))
    esccmd.DECSET(esccmd.DECAWM)
    escio.Write("abc")

    AssertScreenCharsInRectEqual(Rect(1, 2, 1, 2), ["c"])

    esccmd.CUP(Point(size.width() - 1, 1))
    esccmd.DECRESET(esccmd.DECAWM)
    escio.Write("ABC")

    AssertScreenCharsInRectEqual(Rect(size.width() - 1, 1, size.width(), 1), ["AC"])
    AssertScreenCharsInRectEqual(Rect(1, 2, 1, 2), ["c"])

  @classmethod
  def test_DECSET_DECAWM_CursorAtRightMargin(cls):
    """If you start at column 1 and write N+1 characters (where N is the width of
    the window) the cursor's position should go: 1, 2, ..., N, N, 2."""
    esccmd.DECSET(esccmd.DECAWM)
    size = GetScreenSize()

    # 1, 2, ... N - 2
    AssertEQ(GetCursorPosition().x(), 1)
    for _ in range(size.width() - 2):
      escio.Write("x")
    AssertEQ(GetCursorPosition().x(), size.width() - 1)

    # Write the N-1th character, cursor enters the right margin.
    escio.Write("x")
    AssertEQ(GetCursorPosition().x(), size.width())

    # Nth: cursor still at right margin!
    escio.Write("x")
    AssertEQ(GetCursorPosition().x(), size.width())

    # N+1th: cursor wraps around to second position.
    escio.Write("x")
    AssertEQ(GetCursorPosition().x(), 2)

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECAWM_OnRespectsLeftRightMargin(cls):
    """Auto-wrap mode on respects left-right margins."""
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(5, 9)
    esccmd.DECSTBM(5, 9)
    esccmd.CUP(Point(8, 9))
    esccmd.DECSET(esccmd.DECAWM)
    escio.Write("abcdef")

    AssertScreenCharsInRectEqual(Rect(5, 8, 9, 9), [empty() * 3 + "ab", "cdef" + empty()])

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECAWM_OffRespectsLeftRightMargin(cls):
    """Auto-wrap mode off respects left-right margins."""
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(5, 9)
    esccmd.DECSTBM(5, 9)
    esccmd.CUP(Point(8, 9))
    esccmd.DECRESET(esccmd.DECAWM)
    escio.Write("abcdef")

    AssertEQ(GetCursorPosition().x(), 9)
    AssertScreenCharsInRectEqual(Rect(5, 8, 9, 9), [empty() * 5, empty() * 3 + "af"])

  @classmethod
  def test_DECSET_DECAWM_TabDoesNotWrapAround(cls):
    """In auto-wrap mode, tabs to not wrap to the next line."""
    esccmd.DECSET(esccmd.DECAWM)
    size = GetScreenSize()
    for _ in range(size.width() // 8 + 2):
      escio.Write(TAB)
    AssertEQ(GetCursorPosition().x(), size.width())
    AssertEQ(GetCursorPosition().y(), 1)
    escio.Write("X")

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECAWM_NoLineWrapOnTabWithLeftRightMargin(cls):
    """Check if there's no line wrap for a tab at the right margin."""
    esccmd.DECSET(esccmd.DECAWM)
    esccmd.XTERM_WINOPS(esccmd.WINOP_RESIZE_CHARS,
                        24,
                        80)
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(10, 20)

    # Move to origin and tab thrice. Should stop at right margin.
    AssertEQ(GetCursorPosition(), Point(1, 1))
    escio.Write(TAB)
    AssertEQ(GetCursorPosition(), Point(9, 1))
    escio.Write(TAB)
    AssertEQ(GetCursorPosition(), Point(17, 1))
    escio.Write(TAB)
    AssertEQ(GetCursorPosition(), Point(20, 1))
    escio.Write(TAB)
    AssertEQ(GetCursorPosition(), Point(20, 1))
