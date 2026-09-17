import escargs
import esccmd
from escutil import knownBug, vtLevel, ReadSelectionOrSetting

class DECRQSSTests(object):

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="xterm", reason="Not implemented.")
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  @knownBug(terminal="iTerm2beta", reason="Not implemented.")
  def test_DECRQSS_DECELF(cls):
    '''Report: Enable local functions'''
    esccmd.DECELF(0)
    ReadSelectionOrSetting('+q', '0')

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="xterm", reason="Not implemented.")
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  @knownBug(terminal="iTerm2beta", reason="Not implemented.")
  def test_DECRQSS_DECLFKC(cls):
    '''Report: Enable local function key control'''
    esccmd.DECLFKC(0)
    ReadSelectionOrSetting('*}', '0')

  @classmethod
  @vtLevel(3)
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  @knownBug(terminal="iTerm2beta", reason="Not implemented.")
  def test_DECRQSS_DECSASD(cls):
    '''Report: Select active status display'''
    esccmd.DECSASD(0)
    ReadSelectionOrSetting('$}', '0')

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  @knownBug(terminal="iTerm2beta", reason="Not implemented.")
  def test_DECRQSS_DECSACE(cls):
    '''Report: Select attribute change extent'''
    esccmd.DECSACE(0)
    ReadSelectionOrSetting('*x', '0')

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  def test_DECRQSS_DECSCA(cls):
    '''Report: Set character attribute'''
    esccmd.DECSCA(1)
    ReadSelectionOrSetting('"q', '1')

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="iTerm2", reason="VT400 not implemented yet (will report a lower value).")
  @knownBug(terminal="iTerm2beta", reason="VT400 not implemented yet (will report a lower value).")
  def test_DECRQSS_DECSCL(cls):
    '''Report: Set conformance level'''
    esccmd.DECSCL(65, 1)
    expect = '6' + str(escargs.args.max_vt_level) + ';1'
    ReadSelectionOrSetting('"p', expect)

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  def test_DECRQSS_DECSTBM(cls):
    '''Report: Set top and bottom margins'''
    esccmd.DECSTBM(5, 6)
    ReadSelectionOrSetting('r', '5;6')

  @classmethod
  @vtLevel(4)
  def test_DECRQSS_SGR(cls):
    """Report: Select graphic rendition"""
    esccmd.SGR(1)
    ReadSelectionOrSetting('m', '0;1')

  @classmethod
  @vtLevel(4)
  def test_DECRQSS_DECSCUSR(cls):
    """Report: Set cursor style"""
    esccmd.DECSCUSR(4)
    ReadSelectionOrSetting(' q', '4')

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  def test_DECRQSS_DECSLRM(cls):
    """Report: Set left and right margins"""
    esccmd.DECSET(esccmd.DECLRMM)
    esccmd.DECSLRM(3, 4)
    ReadSelectionOrSetting('s', '3;4')

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  def test_DECRQSS_DECSLPP(cls):
    """Report: Set number of lines per page"""
    esccmd.XTERM_WINOPS(27)
    ReadSelectionOrSetting('t', '27')

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="xterm", reason="Not implemented.")
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  @knownBug(terminal="iTerm2beta", reason="Not implemented.")
  def test_DECRQSS_DECSMKR(cls):
    """Report: Set modifier key reporting"""
    esccmd.DECSMKR(0)
    ReadSelectionOrSetting('+r', '0')

  @classmethod
  @vtLevel(4)
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  @knownBug(terminal="iTerm2beta", reason="Not implemented.")
  def test_DECRQSS_DECSNLS(cls):
    """Report: Set number of lines per screen"""
    esccmd.DECSNLS(24)
    ReadSelectionOrSetting('*|', '24')

  @classmethod
  @vtLevel(3)
  @knownBug(terminal="iTerm2", reason="Not implemented.")
  @knownBug(terminal="iTerm2beta", reason="Not implemented.")
  def test_DECRQSS_DECSSDT(cls):
    """Report: Set status line type"""
    esccmd.DECSSDT(0)
    ReadSelectionOrSetting('$~', '0')
