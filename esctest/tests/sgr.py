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

