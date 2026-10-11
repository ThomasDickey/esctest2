"""These are related tests for DEC rectangle operations."""

from tests.rectangle_attr import RectangleAttrTests
import esccmd
from escutil import knownBug

class DECRARA_Tests(RectangleAttrTests):
  """These are related tests for DECRARA (reverse attribute in rectangle)."""

  def __init__(self, decsace):
    RectangleAttrTests.__init__(self, decsace)
    self.selftest()

  def change(self, top=None, left=None, bottom=None, right=None, sgr=None):
    esccmd.DECSACE(self.decsace())
    esccmd.DECRARA(top, left, bottom, right, sgr)
    esccmd.DECSACE(0)

  @classmethod
  def compute_unchanged(cls, attr, changes):
    """ Compute attributes for unchanged cells."""
    required=[]
    disallowed=[]
    for sm, _rm in esccmd.SGR_PAIRS:
      if sm in attr:
        required += [sm]
      elif sm in changes:
        disallowed += [sm]

    return [required, disallowed]

  @classmethod
  def compute_changes(cls, attr, changes):
    """ Compute attributes for changed cells. Note this doesn't support
    SGR 30...37, 40...47."""
    required=[code for code in attr if esccmd.is_set_SGR(code)]
    disallowed=[]

    for code in changes:
      if code == esccmd.SGR_RESET:
        for code2 in [esccmd.SGR_BOLD,
                      esccmd.SGR_UNDERLINE,
                      esccmd.SGR_BLINK,
                      esccmd.SGR_INVERSE]:
          if code2 in required:
            required.remove(code2)
            if not code2 in disallowed:
              disallowed += [code2]
          else:
            required += [code2]
            if code2 in disallowed:
              disallowed.remove(code2)

      elif esccmd.is_set_SGR(code):
        if code in required:
          required.remove(code)
          if not code in disallowed:
            disallowed += [code]
        else:
          required += [code]
          if code in disallowed:
            disallowed.remove(code)

    return [required, disallowed]

  def selftest(self):
    attr = [esccmd.SGR_BOLD]
    changes = [esccmd.SGR_UNDERLINE, esccmd.SGR_RESET_BOLD]
    assert self.compute_unchanged(attr, changes) == [attr, [esccmd.SGR_UNDERLINE]]
    assert self.compute_changes(attr, changes) == [[esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE], []]

    attr = [esccmd.SGR_BOLD]
    changes = [esccmd.SGR_UNDERLINE, esccmd.SGR_BOLD]
    assert self.compute_unchanged(attr, changes) == [attr, [esccmd.SGR_UNDERLINE]]
    assert self.compute_changes(attr, changes) == [[esccmd.SGR_UNDERLINE], [esccmd.SGR_BOLD]]

    attr = changes = [esccmd.SGR_RESET]
    assert self.compute_unchanged(attr, changes) == [[], []]
    assert self.compute_changes(attr, changes) == [[esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE, esccmd.SGR_BLINK, esccmd.SGR_INVERSE], []]

    attr = [esccmd.SGR_RESET]
    changes = [esccmd.SGR_RESET, esccmd.SGR_BOLD]
    assert self.compute_unchanged(attr, changes) == [[], [esccmd.SGR_BOLD]]
    assert self.compute_changes(attr, changes) == [[esccmd.SGR_UNDERLINE, esccmd.SGR_BLINK, esccmd.SGR_INVERSE], [esccmd.SGR_BOLD]]

class DECRARA_RectangleTests(DECRARA_Tests):

  def __init__(self):
    DECRARA_Tests.__init__(self, decsace=esccmd.DECSACE_RECTANGLE)

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_basic(self):
    self.changeRectangle_basic()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_supportedAttributes(self):
    self.changeRectangle_supportedAttributes()

  def test_DECRARA_attributeSetAndReset(self):
    self.changeRectangle_attributeSetAndReset()

  @knownBug(terminal="iTerm2", reason="Not implemented", noop=True)
  def test_DECRARA_invalidRectDoesNothing(self):
    self.changeRectangle_invalidRectDoesNothing()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_defaultArgs(self):
    self.changeRectangle_defaultArgs()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_SGRZeroResets(self):
    self.changeRectangle_SGRZeroResets()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_respectsOriginMode(self):
    self.changeRectangle_respectsOriginMode()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_overlyLargeSourceClippedToScreenSize(self):
    self.changeRectangle_overlyLargeSourceClippedToScreenSize()

  @knownBug(terminal="iTerm2", reason="Not implemented", noop=True)
  def test_DECRARA_cursorDoesNotMove(self):
    self.changeRectangle_cursorDoesNotMove()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_ignoresMargins(self):
    self.changeRectangle_ignoresMargins()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_outsideMarginsInOriginMode(self):
    self.changeRectangle_outsideMarginsInOriginMode()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_unoccupiedCells(self):
    self.changeRectangle_unoccupiedCells()

class DECRARA_StreamTests(DECRARA_Tests):

  def __init__(self):
    DECRARA_Tests.__init__(self, decsace=esccmd.DECSACE_STREAM)

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_basic(self):
    self.changeRectangle_basic()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_supportedAttributes(self):
    self.changeRectangle_supportedAttributes()

  def test_DECRARA_attributeSetAndReset(self):
    self.changeRectangle_attributeSetAndReset()

  @knownBug(terminal="iTerm2", reason="Not implemented", noop=True)
  def test_DECRARA_invalidRectDoesNothing(self):
    self.changeRectangle_invalidRectDoesNothing()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_defaultArgs(self):
    self.changeRectangle_defaultArgs()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_SGRZeroResets(self):
    self.changeRectangle_SGRZeroResets()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_respectsOriginMode(self):
    self.changeRectangle_respectsOriginMode()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_overlyLargeSourceClippedToScreenSize(self):
    self.changeRectangle_overlyLargeSourceClippedToScreenSize()

  @knownBug(terminal="iTerm2", reason="Not implemented", noop=True)
  def test_DECRARA_cursorDoesNotMove(self):
    self.changeRectangle_cursorDoesNotMove()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_ignoresMargins(self):
    self.changeRectangle_ignoresMargins()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_outsideMarginsInOriginMode(self):
    self.changeRectangle_outsideMarginsInOriginMode()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECRARA_unoccupiedCells(self):
    self.changeRectangle_unoccupiedCells()
