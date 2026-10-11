"""These are related tests for DEC rectangle operations."""

from tests.rectangle_attr import RectangleAttrTests
import esccmd
from escutil import knownBug

class DECCARA_Tests(RectangleAttrTests):
  """These are related tests for DECCARA (change attribute in rectangle)."""

  def __init__(self, decsace):
    RectangleAttrTests.__init__(self, decsace)
    self.selftest()

  def change(self, top=None, left=None, bottom=None, right=None, sgr=None):
    esccmd.DECSACE(self.decsace())
    esccmd.DECCARA(top, left, bottom, right, sgr)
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

    for sm, rm in esccmd.SGR_PAIRS:
      if sm in changes:
        if not sm in required:
          required += [sm]
        if sm in disallowed:
          disallowed.remove(sm)

      if rm in changes:
        if rm == esccmd.SGR_RESET:
          disallowed += [code for code in required if not code in disallowed]
          required=[]
        elif sm in required:
          required.remove(sm)
          disallowed += [sm]

    return [required, disallowed]

  def selftest(self):
    attr = [esccmd.SGR_BOLD]
    changes = [esccmd.SGR_UNDERLINE, esccmd.SGR_RESET_BOLD]
    assert self.compute_unchanged(attr, changes) == [attr, [esccmd.SGR_UNDERLINE]]
    assert self.compute_changes(attr, changes) == [[esccmd.SGR_UNDERLINE], attr]

    attr = [esccmd.SGR_RESET]
    changes = [esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE, esccmd.SGR_BLINK, esccmd.SGR_INVERSE]
    assert self.compute_unchanged(attr, changes) == [[], changes]
    assert self.compute_changes(attr, changes) == [changes, []]

    attr = [esccmd.SGR_RESET]
    changes = [esccmd.SGR_RESET_BOLD, esccmd.SGR_ITALICS, esccmd.SGR_UNDERLINE_DOUBLE]
    assert self.compute_unchanged(attr, changes) == [[], [esccmd.SGR_ITALICS, esccmd.SGR_UNDERLINE_DOUBLE]]
    assert self.compute_changes(attr, changes) == [[esccmd.SGR_ITALICS, esccmd.SGR_UNDERLINE_DOUBLE], []]

    attr = [esccmd.SGR_RESET]
    changes = [esccmd.SGR_BOLD]
    assert self.compute_unchanged(attr, changes) == [[], [esccmd.SGR_BOLD]]
    assert self.compute_changes(attr, changes) == [[esccmd.SGR_BOLD], []]

    attr = [esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE]
    changes = [esccmd.SGR_BOLD, esccmd.SGR_RESET_BOLD]
    assert self.compute_unchanged(attr, changes) == [[esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE],[]]
    assert self.compute_changes(attr, changes) == [[esccmd.SGR_UNDERLINE], [esccmd.SGR_BOLD]]

    attr = [esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE]
    changes = [esccmd.SGR_RESET]
    assert self.compute_unchanged(attr, changes) == [[esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE], []]
    assert self.compute_changes(attr, changes) == [[], [esccmd.SGR_BOLD, esccmd.SGR_UNDERLINE]]

class DECCARA_RectangleTests(DECCARA_Tests):

  def __init__(self):
    DECCARA_Tests.__init__(self, decsace=esccmd.DECSACE_RECTANGLE)

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_basic(self):
    self.changeRectangle_basic()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_supportedAttributes(self):
    self.changeRectangle_supportedAttributes()

  def test_DECCARA_attributeSetAndReset(self):
    self.changeRectangle_attributeSetAndReset()

  @knownBug(terminal="iTerm2", reason="Not implemented", noop=True)
  def test_DECCARA_invalidRectDoesNothing(self):
    self.changeRectangle_invalidRectDoesNothing()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_defaultArgs(self):
    self.changeRectangle_defaultArgs()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_SGRZeroResets(self):
    self.changeRectangle_SGRZeroResets()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_respectsOriginMode(self):
    self.changeRectangle_respectsOriginMode()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_overlyLargeSourceClippedToScreenSize(self):
    self.changeRectangle_overlyLargeSourceClippedToScreenSize()

  @knownBug(terminal="iTerm2", reason="Not implemented", noop=True)
  def test_DECCARA_cursorDoesNotMove(self):
    self.changeRectangle_cursorDoesNotMove()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_ignoresMargins(self):
    self.changeRectangle_ignoresMargins()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_outsideMarginsInOriginMode(self):
    self.changeRectangle_outsideMarginsInOriginMode()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_unoccupiedCells(self):
    self.changeRectangle_unoccupiedCells()

class DECCARA_StreamTests(DECCARA_Tests):

  def __init__(self):
    DECCARA_Tests.__init__(self, decsace=esccmd.DECSACE_STREAM)

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_basic(self):
    self.changeRectangle_basic()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_supportedAttributes(self):
    self.changeRectangle_supportedAttributes()

  def test_DECCARA_attributeSetAndReset(self):
    self.changeRectangle_attributeSetAndReset()

  @knownBug(terminal="iTerm2", reason="Not implemented", noop=True)
  def test_DECCARA_invalidRectDoesNothing(self):
    self.changeRectangle_invalidRectDoesNothing()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_defaultArgs(self):
    self.changeRectangle_defaultArgs()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_SGRZeroResets(self):
    self.changeRectangle_SGRZeroResets()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_respectsOriginMode(self):
    self.changeRectangle_respectsOriginMode()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_overlyLargeSourceClippedToScreenSize(self):
    self.changeRectangle_overlyLargeSourceClippedToScreenSize()

  @knownBug(terminal="iTerm2", reason="Not implemented", noop=True)
  def test_DECCARA_cursorDoesNotMove(self):
    self.changeRectangle_cursorDoesNotMove()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_ignoresMargins(self):
    self.changeRectangle_ignoresMargins()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_outsideMarginsInOriginMode(self):
    self.changeRectangle_outsideMarginsInOriginMode()

  @knownBug(terminal="iTerm2", reason="Not implemented")
  def test_DECCARA_unoccupiedCells(self):
    self.changeRectangle_unoccupiedCells()
