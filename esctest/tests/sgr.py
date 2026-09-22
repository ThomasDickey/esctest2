import esccmd
import escio
from esclog import LogDebug
from escutil import AssertCharHasSGR, knownBug, vtLevel
from esctypes import Point

class SGRTests(object):

  @classmethod
  def exerciseVideoAttribute(cls, name, sm, rm):
    LogDebug("SGR " + name)
    escio.Write("x")
    esccmd.SGR(sm)
    escio.Write("y")
    AssertCharHasSGR(Point(2, 1),
                     [esccmd.SGR_RESET,
                      sm],
                     [rm])
    esccmd.SGR(rm)
    escio.Write("z")
    AssertCharHasSGR(Point(3, 1),
                     [esccmd.SGR_RESET],
                     [sm, rm])

  @classmethod
  def indexedFG(cls, color):
    return f"{esccmd.SGR_FG_EXTEND}:{esccmd.SGR_EXTEND_INDEXED}:{color}"

  @classmethod
  def indexedBG(cls, color):
    return f"{esccmd.SGR_BG_EXTEND}:{esccmd.SGR_EXTEND_INDEXED}:{color}"

  @classmethod
  def directFormat(cls, color, space = None):
    result = f":{color[0]}:{color[1]}:{color[2]}"
    if space is not None:
      result = f"{space}{result}"
    return result

  @classmethod
  def directFG(cls, color, space = None):
    data = cls.directFormat(color, space)
    return f"{esccmd.SGR_FG_EXTEND}:{esccmd.SGR_EXTEND_DIRECT}:{data}"

  @classmethod
  def directBG(cls, color, space = None):
    data = cls.directFormat(color, space)
    return f"{esccmd.SGR_BG_EXTEND}:{esccmd.SGR_EXTEND_DIRECT}:{data}"

  @classmethod
  def checkPoint(cls, expect, x, y):
    if len(expect) > 1:
      AssertCharHasSGR(
        Point(x, y),
        [esccmd.SGR_RESET, expect])
    else:
      AssertCharHasSGR(
        Point(x, y),
        [esccmd.SGR_RESET] + expect)

  @vtLevel(1)
  def test_SGR_Bold(self):
    """Tests bold."""
    self.exerciseVideoAttribute("Bold",
                                esccmd.SGR_BOLD,
                                esccmd.SGR_RESET_BOLD)

  def test_SGR_Dim(self):
    """Tests dim."""
    self.exerciseVideoAttribute("Dim",
                                esccmd.SGR_DIM,
                                esccmd.SGR_RESET_BOLD)

  def test_SGR_Italics(self):
    """Tests italics."""
    self.exerciseVideoAttribute("Italics",
                                esccmd.SGR_ITALICS,
                                esccmd.SGR_RESET_ITALICS)

  @vtLevel(1)
  def test_SGR_Underline(self):
    """Tests underline."""
    self.exerciseVideoAttribute("Underline",
                                esccmd.SGR_UNDERLINE,
                                esccmd.SGR_RESET_UNDERLINE)

  @vtLevel(1)
  def test_SGR_Blink(self):
    """Tests blink."""
    self.exerciseVideoAttribute("Blink",
                                esccmd.SGR_BLINK,
                                esccmd.SGR_RESET_BLINK)

  @knownBug(terminal="xterm", reason="Not implemented.")
  def test_SGR_BlinkFast(self):
    """Tests blink rapidly."""
    self.exerciseVideoAttribute("BlinkFast",
                                esccmd.SGR_BLINK_FAST,
                                esccmd.SGR_RESET_BLINK)

  @vtLevel(1)
  def test_SGR_Inverse(self):
    """Tests inverse."""
    self.exerciseVideoAttribute("Inverse",
                                esccmd.SGR_INVERSE,
                                esccmd.SGR_RESET_INVERSE)

  @vtLevel(2)
  def test_SGR_Concealed(self):
    """Tests concealed."""
    self.exerciseVideoAttribute("Concealed",
                                esccmd.SGR_CONCEALED,
                                esccmd.SGR_RESET_CONCEALED)

  def test_SGR_CrossedOut(self):
    """Tests crossed out."""
    self.exerciseVideoAttribute("CrossedOut",
                                esccmd.SGR_CROSSED_OUT,
                                esccmd.SGR_RESET_CROSSED_OUT)

  def test_SGR_DoublyUnderlined(self):
    """Tests doubly underlined."""
    self.exerciseVideoAttribute("DoublyUnderlined",
                                esccmd.SGR_UNDERLINE_DOUBLE,
                                esccmd.SGR_RESET_UNDERLINE)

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

  def test_SGR_DirectForeground_Default(self):
    """Tests direct color foreground with default colorspace."""
    color = [127, 0, 255]
    param = self.directFG(color)
    esccmd.SGR(param)
    escio.Write("x")
    AssertCharHasSGR(
        Point(1, 1),
        [[esccmd.SGR_FG_EXTEND, esccmd.SGR_EXTEND_DIRECT, None] + color])

  def test_SGR_DirectBackground_Default(self):
    """Tests direct color background with default colorspace."""
    color = [127, 0, 255]
    param = self.directBG(color)
    esccmd.SGR(param)
    escio.Write("x")
    AssertCharHasSGR(
        Point(1, 1),
        [[esccmd.SGR_BG_EXTEND, esccmd.SGR_EXTEND_DIRECT, None] + color])

  def test_SGR_DirectForeground_Explicit(self):
    """Tests direct color foreground with explicit colorspace."""
    color = [127, 0, 255]
    param = self.directFG(color, "2")
    esccmd.SGR(param)
    escio.Write("x")
    AssertCharHasSGR(
        Point(1, 1),
        [[esccmd.SGR_FG_EXTEND, esccmd.SGR_EXTEND_DIRECT, 2] + color])

  def test_SGR_DirectBackground_Explicit(self):
    """Tests direct color background with explicit colorspace."""
    color = [127, 0, 255]
    param = self.directBG(color, "3")
    esccmd.SGR(param)
    escio.Write("x")
    AssertCharHasSGR(
        Point(1, 1),
        [[esccmd.SGR_BG_EXTEND, esccmd.SGR_EXTEND_DIRECT, 3] + color])
