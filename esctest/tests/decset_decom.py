"""These are related tests for DECSET/DECOM."""

from esctypes import Point, Rect
from escutil import AssertScreenCharsInRectEqual
from escutil import vtLevel
import esccmd
import escio

class DECSET_DECOM_Tests():
  """These are basic tests of DECOM (origin mode)."""

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECOM(cls):
    """Set origin mode. Cursor positioning is relative to the scroll region's
    top left."""
    # Origin mode allows cursor addressing relative to a user-defined origin.
    # This mode resets when the terminal is powered up or reset. It does not
    # affect the erase in display (ED) function.
    esccmd.DECSTBM(5, 7)
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(5, 7)
    esccmd.DECSET(esccmd.DECOM)
    esccmd.CUP(Point(1, 1))
    escio.Write("X")

    esccmd.DECRESET(esccmd.DECLRMM)
    esccmd.DECSTBM()

    # Still in origin mode but origin at 1,1. DECRQCRA respects origin
    # mode, so this is an extra wrinkle in this test.
    AssertScreenCharsInRectEqual(Rect(5, 5, 5, 5), ["X"])

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECOM_SoftReset(cls):
    """Soft reset turns off DECOM."""
    esccmd.DECSTBM(5, 7)
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(5, 7)
    esccmd.DECSET(esccmd.DECOM)
    esccmd.DECSTR()
    esccmd.CHA(1)
    esccmd.VPA(1)
    escio.Write("X")

    AssertScreenCharsInRectEqual(Rect(1, 1, 1, 1), ["X"])

  @classmethod
  @vtLevel(4)
  def test_DECSET_DECOM_DECRQCRA(cls):
    """DECRQCRA should be relative to the origin in origin mode. DECRQCRA
    doesn't have its own test so this is tested here instead."""
    esccmd.CUP(Point(5, 5))
    escio.Write("X")

    esccmd.DECSTBM(5, 7)
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(5, 7)
    esccmd.DECSET(esccmd.DECOM)

    AssertScreenCharsInRectEqual(Rect(1, 1, 1, 1), ["X"])
