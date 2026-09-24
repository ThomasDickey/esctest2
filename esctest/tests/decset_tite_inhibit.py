"""These are related tests for DECSET/xterm's TiteInhibit."""

from tests.save_restore_cursor import SaveRestoreCursorTests
import esccmd

class DECSET_TiteInhibit_Tests(SaveRestoreCursorTests):
  """Check if cursor position is maintained in alternate screen switching."""
  def __init__(self):
    SaveRestoreCursorTests.__init__(self)

  @classmethod
  def saveCursor(cls):
    esccmd.DECSET(esccmd.SaveRestoreCursor)

  @classmethod
  def restoreCursor(cls):
    esccmd.DECRESET(esccmd.SaveRestoreCursor)
