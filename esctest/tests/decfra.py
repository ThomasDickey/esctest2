"""These are functions for testing rectangle operations."""

import esccmd

from tests.rectangle_fill import RectangleFillTests

CHARACTER = "%"

class DECFRATests(RectangleFillTests):
  """These are functions for testing DECFRA (Fill Rectangular Area)."""

  def fill(self, top=None, left=None, bottom=None, right=None, character=ord(CHARACTER)):
    esccmd.DECFRA(character, top, left, bottom, right)

  def characters(self, _point, count):
    return CHARACTER * count

  def test_DECFRA_basic(self):
    self.fillRectangle_basic()

  def test_DECFRA_invalidRectDoesNothing(self):
    self.fillRectangle_invalidRectDoesNothing()

  def test_DECFRA_defaultArgs(self):
    self.fillRectangle_defaultArgs()

  def test_DECFRA_defaultArgsCharacterNone(self):
    self.fillRectangle_defaultArgsCharacter(None)

  def test_DECFRA_defaultArgsCharacterZero(self):
    self.fillRectangle_defaultArgsCharacter(0)

  def test_DECFRA_respectsOriginMode(self):
    self.fillRectangle_respectsOriginMode()

  def test_DECFRA_overlyLargeSourceClippedToScreenSize(self):
    self.fillRectangle_overlyLargeSourceClippedToScreenSize()

  def test_DECFRA_cursorDoesNotMove(self):
    self.fillRectangle_cursorDoesNotMove()

  def test_DECFRA_ignoresMargins(self):
    self.fillRectangle_ignoresMargins()

  def test_DECFRA_outsideMarginsInOriginMode(self):
    self.fillRectangle_outsideMarginsInOriginMode()
