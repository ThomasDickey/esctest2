"""These are related tests for DECSET/DECRST."""

from esc import CR, empty
from esctypes import Point, Rect
from escutil import AssertEQ
from escutil import AssertScreenCharsInRectEqual
from escutil import GetCursorPosition
from escutil import knownBug
from escutil import vtLevel
import escargs
import esccmd
import escio

class DECSET_DECLRMM_Tests():
  """These are basic tests of DECLRMM (left/right margin mode)."""

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECLRMM(cls):
    """Left-right margin. This is tested extensively in many other places as well."""
    # Turn on margins and write.
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(2, 4)
    escio.Write("abcdefgh")
    esccmd.DECRESET(esccmd.DECLRMM)

    AssertScreenCharsInRectEqual(Rect(1, 1, 4, 3),
                                 ["abcd",
                                  empty() + "efg",
                                  empty() + "h" + empty() * 2])

    # Turn off margins.
    esccmd.CUP(Point(1, 1))
    escio.Write("ABCDEFGH")
    AssertScreenCharsInRectEqual(Rect(1, 1, 8, 1), ["ABCDEFGH"])

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECLRMM_MarginsResetByDECSTR(cls):
    """Check if left/right margins are reset by DECSTR."""
    esccmd.DECSLRM(2, 4)
    esccmd.DECSTR()
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.CUP(Point(3, 3))
    escio.Write("abc")
    AssertEQ(GetCursorPosition().x(), 6)

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="iTerm2", reason="Not implemented")
  @knownBug(terminal="iTerm2beta", reason="Erase fills rather than clears.")
  def test_DECSET_DECLRMM_ModeResetByDECSTR(cls):
    """ DEC STD 070 says DECSTR resets left/right mode."""
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSTR()
    esccmd.DECSLRM(2, 4)
    esccmd.CUP(Point(3, 3))
    escio.Write("abc")
    AssertEQ(GetCursorPosition().x(), 6)

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECLRMM_SetLeft(cls):
    """Test with only the left-margin set."""
    left = 4
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(left, None)
    esccmd.CUP(Point(8, 1))
    escio.Write(CR)
    col = left if escargs.args.xterm_margin_opts & 1 else 1
    escio.Write("abcdefgh")
    esccmd.DECRESET(esccmd.DECLRMM)

    AssertScreenCharsInRectEqual(Rect(col, 1, col + 7, 1), ["abcdefgh"])

    esccmd.CUP(Point(8, 1))
    escio.Write(CR)
    escio.Write("ABCDEFGH")
    AssertScreenCharsInRectEqual(Rect(1, 1, 8, 1), ["ABCDEFGH"])

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECLRMM_SetRight(cls):
    """Test with only the right-margin set."""
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(None, 4)
    escio.Write("abcdefgh")
    esccmd.DECRESET(esccmd.DECLRMM)

    AssertScreenCharsInRectEqual(Rect(1, 1, 4, 2), ["abcd", "efgh"])

    esccmd.CUP(Point(1, 1))
    escio.Write("ABCDEFGH")
    AssertScreenCharsInRectEqual(Rect(1, 1, 8, 1), ["ABCDEFGH"])
