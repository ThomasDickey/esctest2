"""SGR Tests use XTREPORTSGR to determine which video/color attributes the
terminal supports."""

import esccmd
import escio
from esclog import LogDebug
from escutil import AssertCharHasSGR
from esctypes import Point

class SGRTests():
  """This class has useful functions for testing a variety of attributes."""

  @classmethod
  def exerciseVideoAttribute(cls, name, sm, rm):
    """The noncolor/video attributes have set/reset modes."""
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
    """Return the parameters needed to set an indexed color foreground."""
    return f"{esccmd.SGR_FG_EXTEND}:{esccmd.SGR_EXTEND_INDEXED}:{color}"

  @classmethod
  def indexedBG(cls, color):
    """Return the parameters needed to set an indexed color background."""
    return f"{esccmd.SGR_BG_EXTEND}:{esccmd.SGR_EXTEND_INDEXED}:{color}"

  @classmethod
  def directFormat(cls, color, space = None):
    """Common formatting for direct color foreground and background."""
    result = f":{color[0]}:{color[1]}:{color[2]}"
    if space is not None:
      result = f"{space}{result}"
    return result

  @classmethod
  def directFG(cls, color, space = None):
    """Return the parameters needed to set a direct color foreground."""
    data = cls.directFormat(color, space)
    return f"{esccmd.SGR_FG_EXTEND}:{esccmd.SGR_EXTEND_DIRECT}:{data}"

  @classmethod
  def directBG(cls, color, space = None):
    """Return the parameters needed to set a direct color background."""
    data = cls.directFormat(color, space)
    return f"{esccmd.SGR_BG_EXTEND}:{esccmd.SGR_EXTEND_DIRECT}:{data}"

  @classmethod
  def checkPoint(cls, expect, x, y):
    """Check the graphic rendition at a given point on the screen."""
    if len(expect) > 1:
      AssertCharHasSGR(
        Point(x, y),
        [esccmd.SGR_RESET, expect])
    else:
      AssertCharHasSGR(
        Point(x, y),
        [esccmd.SGR_RESET] + expect)
