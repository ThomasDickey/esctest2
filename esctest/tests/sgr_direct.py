"""Test direct colors using XTREPORTSGR."""

import esccmd
import escio
from escutil import AssertCharHasSGR
from esctypes import Point

from tests.sgr import SGRTests

class DirectColorSGRTests(SGRTests):
  """Test direct-color support by setting specific colors on cells in the
  screen, and asking xterm for the resulting graphic rendition.

  ITU-R Rec.  T.412-199303 section 9.1 states that the default color space
  (0) is RGB, and that other values may be used for CMY(K), CMY, etc.
  It refers to T.414 ISO/IEC 8613-4 for the RGB definition.

  ISO/IEC 8613-6-1994 page 41 defines these choices for the first parameter
  (i.e., SGR_EXTEND_DIRECT):

      0 implementation defined
      1 transparent
      2 direct colour in RGB space
      3 direct colour in CMY space
      4 direct colour in CMYK space
      5 indexed colour

  It goes on to say that if the first parameter is 2, 3, or 4, that the
  second parameter specifies a colour space identifier "referring to a
  colour space definition in the document profile".  No such profile
  exists for terminals, because they are not documents and do not act
  as agents for transmitting documents.  Referring back to T.412, the
  documented value of 0 for RGB would be acceptable, or omitted.  Any
  other value would be an error.
  """
  def __init__(self):
    SGRTests.__init__(self)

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
    param = self.directFG(color, "0")
    esccmd.SGR(param)
    escio.Write("x")
    AssertCharHasSGR(
        Point(1, 1),
        [[esccmd.SGR_FG_EXTEND, esccmd.SGR_EXTEND_DIRECT, None] + color])

  def test_SGR_DirectBackground_Explicit(self):
    """Tests direct color background with explicit colorspace."""
    color = [127, 0, 255]
    param = self.directBG(color, "0")
    esccmd.SGR(param)
    escio.Write("x")
    AssertCharHasSGR(
        Point(1, 1),
        [[esccmd.SGR_BG_EXTEND, esccmd.SGR_EXTEND_DIRECT, None] + color])
