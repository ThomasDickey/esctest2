from esc import empty, LF, VT, FF
import esc
import escargs
import esccmd
import escio
import margins
from escutil import AssertEQ
from escutil import AssertScreenCharsInRectEqual
from escutil import GetCursorPosition
from escutil import GetScreenSize
from escutil import vtLevel
from esctypes import Point, Rect

# AM and SRM should also be supported but are not currently testable
# because they require user interaction.
class SMTests():

  @classmethod
  @vtLevel(4)
  def test_SM_IRM(cls):
    """Turn on insert mode."""
    escio.Write("abc")
    esccmd.CUP(Point(1, 1))
    esccmd.SM(esccmd.IRM)
    escio.Write("X")
    AssertScreenCharsInRectEqual(Rect(1, 1, 4, 1), ["Xabc"])

  @classmethod
  @vtLevel(4)
  def test_SM_IRM_DoesNotWrapUnlessCursorAtMargin(cls):
    """Insert mode does not cause wrapping."""
    size = GetScreenSize()
    escio.Write("a" * (size.width() - 1))
    escio.Write("b")
    esccmd.CUP(Point(1, 1))
    esccmd.SM(esccmd.IRM)
    AssertScreenCharsInRectEqual(Rect(1, 2, 1, 2), [empty()])
    escio.Write("X")
    AssertScreenCharsInRectEqual(Rect(1, 2, 1, 2), [empty()])
    esccmd.CUP(Point(size.width(), 1))
    escio.Write("YZ")
    AssertScreenCharsInRectEqual(Rect(1, 2, 1, 2), ["Z"])

  @classmethod
  @vtLevel(4)
  def test_SM_IRM_TruncatesAtRightMargin(cls):
    """When a left-right margin is set, insert truncates the line at the right margin."""
    esccmd.CUP(Point(5, 1))

    escio.Write("abcdef")

    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(5, 10)

    esccmd.CUP(Point(7, 1))
    esccmd.SM(esccmd.IRM)
    escio.Write("X")
    esccmd.DECRESET(esccmd.DECLRMM)

    AssertScreenCharsInRectEqual(Rect(5, 1, 11, 1), ["abXcde" + empty()])

  @classmethod
  def doLinefeedModeTest(cls, code):
    '''Linefeed mode by default simply allows the code to go down a row,
    causing indexing on reaching the bottom margin.  When set, it first
    moves the active position to the beginning of the current line, or
    (if it starts within left/right margins) to the left margin.'''
    esccmd.RM(esccmd.LNM)
    esccmd.CUP(Point(5, 1))
    escio.Write(code)
    AssertEQ(GetCursorPosition(), Point(5, 2))

    esccmd.SM(esccmd.LNM)
    esccmd.CUP(Point(5, 1))
    escio.Write(code)
    AssertEQ(GetCursorPosition(), Point(1, 2))

  @classmethod
  def doLinefeedModeTest_TB(cls, code, left):
    """Test linefeed mode with top/bottom margins."""
    esccmd.DECALN()
    esccmd.DECSTBM(3, 10)
    esccmd.CUP(Point(5, 12))
    escio.Write(code)
    # the active position should be below the bottom margin
    AssertEQ(GetCursorPosition(), Point(left, 13))

    # at the bottom of the screen, no indexing occurs
    esccmd.CUP(Point(5, GetScreenSize().height()))
    escio.Write(code)
    escio.Write(code)
    if esc.vtLevel >= 4:
      # two rows ending on bottom margin should be nonblank
      bounds = Rect(5, GetScreenSize().height() - 1,
                    5, GetScreenSize().height())
      AssertScreenCharsInRectEqual(bounds, ["E","E"])

    esccmd.CUP(Point(5, 9))
    escio.Write(code)
    escio.Write(code)
    escio.Write(code)
    AssertEQ(GetCursorPosition(), Point(left, 10))

    if esc.vtLevel >= 4:
      # two rows ending on bottom margin should be blank
      bounds = Rect(5, 9,
                    5, 10)
      AssertScreenCharsInRectEqual(bounds, [" "," "])

  @classmethod
  def doLinefeedModeTest_LR(cls, code, enabled):
    """Test linefeed mode with left/right margins.
    See DEC 070
    p 5-57 for new line mode, and
    p 5-58 for carriage_return behavior."""
    top = 5
    left = 10
    right = 15
    bottom = 10
    bounds = Rect(left, top, right, bottom)
    # setup all margins on a filled-screen
    esccmd.DECALN()
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(left, right)
    esccmd.DECSTBM(top, bottom)

    col = 5
    esccmd.CUP(Point(col, 8))   # inside top/bottom, but before left
    escio.Write(code)
    col = 1 if enabled else 5
    AssertEQ(GetCursorPosition(), Point(col, 9))

    col = 20
    start = Point(col, 8)   # inside top/bottom, and after right
    esccmd.CUP(start)
    escio.Write(code)
    if enabled:
      col = margins.lr_with_cr(start, bounds)
      if escargs.args.xterm_version < 413:
        col = left
    AssertEQ(GetCursorPosition(), Point(col, 9))

    col = left + 2
    start = Point(col, 12)      # below bottom, and inside left/right
    esccmd.CUP(start)
    escio.Write(code)
    if enabled:
      col = margins.lr_with_cr(start, bounds)
    AssertEQ(GetCursorPosition(), Point(col, 13))

    col = left + 2
    row = top - 1
    start = Point(col, row)     # inside top/bottom, and inside left/right
    esccmd.CUP(start)
    escio.Write(code)
    if enabled:
      col = margins.lr_with_cr(Point(col, top), bounds)
    AssertEQ(GetCursorPosition(), Point(col, top))

    col = left + 2
    row = bottom - 1
    start = Point(col, row)     # above bottom, and inside left/right
    esccmd.CUP(start)
    escio.Write(code)
    escio.Write(code)
    escio.Write(code)
    if enabled:
      col = margins.lr_with_cr(start, bounds)
    AssertEQ(GetCursorPosition(), Point(col, bottom))
    # last two rows of scroll region should be blank
    bounds = Rect(left, bottom - 1,
                  left, bottom)
    if col == 1:
      AssertScreenCharsInRectEqual(bounds, ["E","E"])
    else:
      AssertScreenCharsInRectEqual(bounds, [" "," "])

    col = left + 2
    row = GetScreenSize().height() - 1
    start = Point(col, row)     # below bottom, and inside left/right
    esccmd.CUP(start)
    escio.Write(code)
    escio.Write(code)
    escio.Write(code)
    if (escargs.args.xterm_margin_opts & 2):
      start = Point(1, row)
    if enabled:
      col = margins.lr_with_cr(start, bounds)
    AssertEQ(GetCursorPosition(), Point(col, GetScreenSize().height()))
    # no indexing should have taken place, bottom row should be nonblank
    bounds = Rect(left, GetScreenSize().height() - 1,
                  left, GetScreenSize().height())
    AssertScreenCharsInRectEqual(bounds, ["E","E"])

  def test_SM_LNM(self):
    """In linefeed mode LF, VT, and FF perform a carriage return after doing
    an index. Also any report with a CR gets a CR LF instead, but I'm not sure
    when that would happen."""
    self.doLinefeedModeTest(LF)
    self.doLinefeedModeTest(VT)
    self.doLinefeedModeTest(FF)

  def test_SM_LNM_TB(self):
    """Test LF/VT/FF in linefeed mode with top/bottom margins."""
    esccmd.RM(esccmd.LNM)
    self.doLinefeedModeTest_TB(LF, 5)
    self.doLinefeedModeTest_TB(VT, 5)
    self.doLinefeedModeTest_TB(FF, 5)
    esccmd.SM(esccmd.LNM)
    self.doLinefeedModeTest_TB(LF, 1)
    self.doLinefeedModeTest_TB(VT, 1)
    self.doLinefeedModeTest_TB(FF, 1)

  @vtLevel(4)
  def test_SM_LNM_LR(self):
    """Test LF/VT/FF in linefeed mode with left/right margins."""
    esccmd.RM(esccmd.LNM)
    self.doLinefeedModeTest_LR(LF, False)
    self.doLinefeedModeTest_LR(VT, False)
    self.doLinefeedModeTest_LR(FF, False)
    esccmd.SM(esccmd.LNM)
    self.doLinefeedModeTest_LR(LF, True)
    self.doLinefeedModeTest_LR(VT, True)
    self.doLinefeedModeTest_LR(FF, True)
