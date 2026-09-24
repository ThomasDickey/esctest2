"""These are related tests for DECSET/XTREVWRAP."""

from esc import BS
from esctypes import Point
from escutil import AssertEQ
from escutil import GetCursorPosition
from escutil import GetScreenSize
import esccmd
import escio

class DECSET_RevWrap_Tests():
  """These are basic tests of XTREVWRAP (reverse wrap)."""

  @classmethod
  def test_DECSET_ReverseWraparound_BS(cls):
    """xterm supports DECSET 45 to toggle 'reverse wraparound'. Both DECAWM and
    45 must be set."""
    # iTerm2 turns reverse wraparound on by default, while xterm does not.
    esccmd.DECSET(esccmd.ReverseWraparound())
    esccmd.DECSET(esccmd.DECAWM)
    esccmd.CUP(Point(1, 2))
    escio.Write(BS)
    AssertEQ(GetCursorPosition().x(), GetScreenSize().width())

  @classmethod
  def test_DECSET_ReverseWraparoundLastCol_BS(cls):
    """If the cursor is in the last column and a character was just output and
    reverse-wraparound is on then backspace by 1 has no effect."""
    esccmd.DECSET(esccmd.ReverseWraparound())
    esccmd.DECSET(esccmd.DECAWM)
    size = GetScreenSize()
    esccmd.CUP(Point(size.width() - 1, 1))
    escio.Write("a")
    AssertEQ(GetCursorPosition().x(), size.width())
    escio.Write("b")
    AssertEQ(GetCursorPosition().x(), size.width())
    escio.Write(BS)
    AssertEQ(GetCursorPosition().x(), size.width())

  @classmethod
  def test_DECSET_ReverseWraparound_Multi(cls):
    """Check if reverse wraparound works at the end of line."""
    size = GetScreenSize()
    esccmd.CUP(Point(size.width() - 1, 1))
    escio.Write("abcd")
    esccmd.DECSET(esccmd.ReverseWraparound())
    esccmd.DECSET(esccmd.DECAWM)
    esccmd.CUB(4)
    AssertEQ(GetCursorPosition().x(), size.width() - 1)

  @classmethod
  def test_DECSET_ResetReverseWraparoundDisablesIt(cls):
    """DECRESET of reverse wraparound prevents it from happening."""
    # Note that iTerm disregards the value of ReverseWraparound when there's a
    # soft EOL on the preceding line and always wraps.
    esccmd.DECRESET(esccmd.ReverseWraparound())
    esccmd.DECSET(esccmd.DECAWM)
    esccmd.CUP(Point(1, 2))
    escio.Write(BS)
    AssertEQ(GetCursorPosition().x(), 1)

  @classmethod
  def test_DECSET_ReverseWraparound_RequiresDECAWM(cls):
    """Reverse wraparound only works if DECAWM is set."""
    # iTerm2 turns reverse wraparound on by default, while xterm does not.
    esccmd.CUP(Point(1, 2))
    esccmd.DECSET(esccmd.ReverseWraparound())
    esccmd.DECRESET(esccmd.DECAWM)
    escio.Write(BS)
    AssertEQ(GetCursorPosition().x(), 1)
