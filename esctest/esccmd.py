from esc import ESC

from escutil import AssertVTLevel
from escutil import GetIndexedColors

import escargs
import escio
import escoding
import esctypes

# DECSET/DECRESET (mixture of DEC and XTerm modes)
DECCKM                              = 1
DECANM                              = 2
DECCOLM                             = 3     # 132-column mode
DECSCLM                             = 4
DECSCNM                             = 5
DECOM                               = 6     # Origin mode
DECAWM                              = 7     # Autowrap
DECARM                              = 8
DECPFF                              = 18
DECPEX                              = 19
DECTCEM                             = 25
DECRLM                              = 34    # Right-to-left mode
DECHEBM                             = 35
DECHEM                              = 36
Allow80To132                        = 40    # Allow 80->132 Mode
MoreFix                             = 41    # Work around bug in more(1) (see details in test_DECSET_MoreFix)
DECNRCM                             = 42
XTREVWRAP                           = 45    # Reverse-wraparound mode (only works on conjunction with DECAWM)
ALTBUF                              = 47    # Switch to alt buf
DECNAKB                             = 57
DECHCCM                             = 60
DECVCCM                             = 61
DECPCCM                             = 64
DECNKM                              = 66
DECBKM                              = 67
DECKBUM                             = 68
DECLRMM                             = 69    # Left/right margin enabled
DECXRLM                             = 73
DECKPM                              = 81
DECNCSM                             = 95    # Clear screen on enabling column mode
DECRLCM                             = 96
DECCRTSM                            = 97
DECARSM                             = 98
DECMCM                              = 99
DECAAM                              = 100
DECCANSM                            = 101
DECNULM                             = 102
DECHDPXM                            = 103
DECESKM                             = 104
DECOSCNM                            = 106
XTREVWRAP2                          = 1045  # Extended Reverse-wraparound mode (only works on conjunction with DECAWM)
OPT_ALTBUF                          = 1047  # Switch to alt buf. DECRESET first clears the alt buf.
SaveRestoreCursor                   = 1048  # Save cursor as in DECSC.
OPT_ALTBUF_CURSOR                   = 1049  # Like 1047 but saves/restores main screen's cursor position.

# Xterm Winops (CSI Ps t)
WINOP_DEICONIFY                     = 1
WINOP_ICONIFY                       = 2
WINOP_MOVE                          = 3
WINOP_RESIZE_PIXELS                 = 4
WINOP_RESIZE_CHARS                  = 8
WINOP_MAXIMIZE                      = 9
WINOP_FULLSCREEN                    = 10
WINOP_REPORT_WINDOW_STATE           = 11
WINOP_REPORT_WINDOW_POSITION        = 13
WINOP_REPORT_WINDOW_SIZE_PIXELS     = 14
WINOP_REPORT_SCREEN_SIZE_PIXELS     = 15
WINOP_REPORT_CHAR_SIZE_PIXELS       = 16
WINOP_REPORT_TEXT_AREA_CHARS        = 18
WINOP_REPORT_SCREEN_SIZE_CHARS      = 19
WINOP_REPORT_ICON_LABEL             = 20
WINOP_REPORT_WINDOW_TITLE           = 21
WINOP_PUSH_TITLE                    = 22
WINOP_POP_TITLE                     = 23

# WINOP_MAXIMIZE sub-commands
WINOP_MAXIMIZE_EXIT                 = 0
WINOP_MAXIMIZE_HV                   = 1
WINOP_MAXIMIZE_V                    = 2
WINOP_MAXIMIZE_H                    = 3

# WINOP_FULLSCREEN sub-commands
WINOP_FULLSCREEN_EXIT               = 0
WINOP_FULLSCREEN_ENTER              = 1
WINOP_FULLSCREEN_TOGGLE             = 2

# WINOP_PUSH_TITLE sub-commands
WINOP_PUSH_TITLE_ICON_AND_WINDOW    = 0
WINOP_PUSH_TITLE_ICON               = 1
WINOP_PUSH_TITLE_WINDOW             = 2

# WINOP_POP_TITLE sub-commands
WINOP_POP_TITLE_ICON_AND_WINDOW     = 0
WINOP_POP_TITLE_ICON                = 1
WINOP_POP_TITLE_WINDOW              = 2

# DECDSR (mostly DEC and XTerm except DSRCPR which is ECMA-48)
DSR_CURSOR_POSITION                 = 6   # DSRCPR and DECXCPR
DSR_PRINTER_PORT                    = 15
DSR_UDK_STATUS                      = 25
DSR_KEYBOARD_STATUS                 = 26
DSR_LOCATOR_STATUS                  = 55
DSR_LOCATOR_TYPE                    = 56
DSR_MACRO_SPACE                     = 62  # DECMSR
DSR_MEMORY_CHECKSUM                 = 63  # DECCKSR
DSR_DATA_INTEGRITY                  = 75
DSR_MULTIPLE_SESSIONS               = 85

# SM/RM (ECMA-48 8.3.125)
GATM                                = 1
KAM                                 = 2
IRM                                 = 4
SRTM                                = 5
VEM                                 = 7
HEM                                 = 10
PUM                                 = 11
SRM                                 = 12
FEAM                                = 13
FETM                                = 14
MATM                                = 15
TTM                                 = 16
SATM                                = 17
TSM                                 = 18
EBM                                 = 19
LNM                                 = 20

# XTSMTITLE (XTerm)
SET_HEX                             = 0
QUERY_HEX                           = 1
SET_UTF8                            = 2
QUERY_UTF8                          = 3

# SGR (ECMA-48 8.3.117)
SGR_RESET                           = 0
SGR_BOLD                            = 1
SGR_DIM                             = 2
SGR_ITALICS                         = 3
SGR_UNDERLINE                       = 4
SGR_BLINK                           = 5
SGR_BLINK_FAST                      = 6
SGR_INVERSE                         = 7
SGR_CONCEALED                       = 8
SGR_CROSSED_OUT                     = 9
# SGR 10 to 20 select fonts
SGR_UNDERLINE_DOUBLE                = 21
SGR_RESET_BOLD                      = 22
SGR_RESET_ITALICS                   = 23
SGR_RESET_UNDERLINE                 = 24
SGR_RESET_BLINK                     = 25
# SGR 26 is "reserved for proportional spacing"
SGR_RESET_INVERSE                   = 27
SGR_RESET_CONCEALED                 = 28
SGR_RESET_CROSSED_OUT               = 29
SGR_FG_ANSI                         = 30
SGR_FG_EXTEND                       = 38
SGR_FG_DEFAULT                      = 39
SGR_BG_ANSI                         = 40
SGR_BG_EXTEND                       = 48
SGR_BG_DEFAULT                      = 49
SGR_FG_AIXTERM                      = 90
SGR_BG_AIXTERM                      = 100

# parameters for SGR_FG_EXTEND and SGR_BG_EXTEND
SGR_EXTEND_DIRECT                   = 2
SGR_EXTEND_INDEXED                  = 5

SGR_PAIRS = [
  (-1,                           SGR_RESET),
  (SGR_BOLD,                     SGR_RESET_BOLD),
  (SGR_ITALICS,                  SGR_RESET_ITALICS),
  (SGR_UNDERLINE,                SGR_RESET_UNDERLINE),
  (SGR_BLINK,                    SGR_RESET_BLINK),
  (SGR_INVERSE,                  SGR_RESET_INVERSE),
  (SGR_CONCEALED,                SGR_RESET_CONCEALED),
  (SGR_CROSSED_OUT,              SGR_RESET_CROSSED_OUT),
  (SGR_UNDERLINE_DOUBLE,         SGR_RESET_UNDERLINE),
  (SGR_FG_EXTEND,                SGR_FG_DEFAULT),
  (SGR_BG_EXTEND,                SGR_BG_DEFAULT),
]

# DECSACE

DECSACE_DEFAULT = 0 # same as STREAM
DECSACE_STREAM = 1
DECSACE_RECTANGLE = 2

def Init():
  for c in range(0, 7):
    SGR_PAIRS.append((SGR_FG_ANSI + c, SGR_FG_DEFAULT))
    SGR_PAIRS.append((SGR_BG_ANSI + c, SGR_BG_DEFAULT))
    SGR_PAIRS.append((SGR_FG_AIXTERM + c, SGR_FG_DEFAULT))
    SGR_PAIRS.append((SGR_BG_AIXTERM + c, SGR_BG_DEFAULT))

# Control sequences

def SCORC():
  """Restore cursor."""
  escio.WriteCSI(final="u")

def SCOSC():
  """Save cursor."""
  escio.WriteCSI(final="s")

def APC():
  """Application Program Command."""
  escio.Write(escio.APC())

def CBT(Pn=None):
  """Move cursor back by Pn tab stops or to left margin. Default is 1."""
  escio.WriteCSI(params=[Pn], final="Z")

def ChangeColor(*args):
  params = [4]
  isQuery = True
  try:
    params.index("?")
  except:
    isQuery = False
  params.extend(args)
  escio.WriteOSC(params, requestsReport=isQuery)

def ChangeDynamicColor(*args):
  params = []
  isQuery = True
  try:
    params.index("?")
  except:
    isQuery = False
  params.extend(args)
  escio.WriteOSC(params, requestsReport=isQuery)

def ChangeSpecialColor(*args):
  if len(args) > 0 and int(args[0]) >= 10:
    params = []
  else:
    params = [4]
  isQuery = True
  try:
    params.index("?")
  except:
    isQuery = False
  params.extend(args)
  for p in range(1, len(params)):
    try:
      q = int(params[p])
      if q < 9:
        params[p] = str(q + GetIndexedColors())
    except:
      pass
  escio.WriteOSC(params, requestsReport=isQuery)

def ChangeSpecialColor2(*args):
  if len(args) > 0 and int(args[0]) >= 10:
    params = []
  else:
    params = [5]
  isQuery = True
  try:
    params.index("?")
  except:
    isQuery = False
  params.extend(args)
  escio.WriteOSC(params, requestsReport=isQuery)

def ChangeWindowTitle(title, bel=False, suppressSideChannel=False):
  """Change the window title."""
  escio.WriteOSC(params=["2", title], bel=bel, requestsReport=suppressSideChannel)

def ChangeIconTitle(title, bel=False, suppressSideChannel=False):
  """Change the icon (tab) title."""
  escio.WriteOSC(params=["1", title], bel=bel, requestsReport=suppressSideChannel)

def ChangeWindowAndIconTitle(title, bel=False, suppressSideChannel=False):
  """Change the window and icon (tab) title."""
  escio.WriteOSC(params=["0", title],
                 bel=bel,
                 requestsReport=suppressSideChannel)
def CHA(Pn=None):
  """Move cursor to Pn column, or first column by default."""
  escio.WriteCSI(params=[Pn], final="G")

def CHT(Ps=None):
  """Move cursor forward by Ps tab stops (default is 1)."""
  escio.WriteCSI(params=[Ps], final="I")

def CNL(Ps=None):
  """Cursor down Ps times and to the left margin."""
  escio.WriteCSI(params=[Ps], final="E")

def CPL(Ps=None):
  """Cursor up Ps times and to the left margin."""
  escio.WriteCSI(params=[Ps], final="F")

def CUB(Ps=None):
  """Cursor left Ps times."""
  escio.WriteCSI(params=[Ps], final="D")

def CUD(Ps=None):
  """Cursor down Ps times."""
  escio.WriteCSI(params=[Ps], final="B")

def CUF(Ps=None):
  """Cursor right Ps times."""
  escio.WriteCSI(params=[Ps], final="C")

def CUP(point=None, row=None, col=None):
  """ Move cursor to |point| """
  if point is None and row is None and col is None:
    escio.WriteCSI(params=[], final="H")
  elif point is None:
    if row is None:
      row = ""
    if col is None:
      escio.WriteCSI(params=[row], final="H")
    else:
      escio.WriteCSI(params=[row, col], final="H")
  else:
    escio.WriteCSI(params=[point.y(), point.x()], final="H")

def CUU(Ps=None):
  """Cursor up Ps times."""
  escio.WriteCSI(params=[Ps], final="A")

def DA(Ps=None):
  """Request primary device attributes."""
  escio.WriteCSI(params=[Ps], final="c")

def DA2(Ps=None):
  """Request secondary device attributes."""
  escio.WriteCSI(params=[Ps], prefix='>', final="c")

def DCH(Ps=None):
  """Delete Ps characters at cursor."""
  escio.WriteCSI(params=[Ps], final="P")

def DCS():
  """Device control string. Prefixes various commands."""
  escio.Write(escio.DCS())

def DECALN():
  """Write test pattern."""
  escio.Write(ESC + "#8")

def DECBI():
  """Index left, scrolling region right if cursor at margin."""
  escio.Write(ESC + "6")

def DECCARA(top, left, bottom, right, sgr):
  """Change attributes in rectangle."""
  AssertVTLevel(4, "DECCARA")
  escio.WriteCSI(params=[top, left, bottom, right] + (sgr if sgr is not None else []), intermediate="$", final="r")

def DECCRA(source_top=None, source_left=None, source_bottom=None,
           source_right=None, source_page=None, dest_top=None,
           dest_left=None, dest_page=None):
  """Copy a region."""
  params = [source_top,
            source_left,
            source_bottom,
            source_right,
            source_page,
            dest_top,
            dest_left,
            dest_page]
  escio.WriteCSI(params=params, intermediate="$", final="v")

def DECDC(Pn=None):
  """Delete column at cursor."""
  escio.WriteCSI(params=[Pn], intermediate="'", final="~")

def DECDHL(x):
  """Double-width, double-height line.
     x = 3: top half
     x = 4: bottom half"""
  escio.Write(ESC + "#" + str(x))

def DECDSR(Ps, Pid=None, suppressSideChannel=False):
  """Send device status request. Does not read response."""
  escio.WriteCSI(params=[Ps, Pid], prefix='?', requestsReport=suppressSideChannel, final='n')

def DECELF(Pn=None):
  """Enable local functions."""
  AssertVTLevel(4, "DECELF")
  escio.WriteCSI(params=[Pn], intermediate="+", final="q")

def DECERA(Pt, Pl, Pb, Pr):
  """Erase rectangle."""
  escio.WriteCSI(params=[Pt, Pl, Pb, Pr], intermediate="$", final="z")

def DECFI():
  """Forward index."""
  escio.Write(ESC + "9")

def DECFRA(Pch, Pt, Pl, Pb, Pr):
  """Fill rectangle with Pch"""
  escio.WriteCSI(params=[Pch, Pt, Pl, Pb, Pr], intermediate="$", final="x")

def DECIC(Pn=None):
  """Insert column at cursor."""
  escio.WriteCSI(params=[Pn], intermediate="'", final="}")

def DECID():
  """Obsolete form of DA."""
  escio.Write(escio.DECID())

def DECLFKC(Pn=None):
  """Enable local function function key control."""
  AssertVTLevel(4, "DECLFKC")
  escio.WriteCSI(params=[Pn], intermediate="*", final="}")

def DECRARA(top, left, bottom, right, sgr):
  """Reverse attributes in rectangle."""
  AssertVTLevel(4, "DECRARA")
  escio.WriteCSI(params=[top, left, bottom, right] + (sgr if sgr is not None else []), intermediate="$", final="t")

def DECRC():
  """Restore the cursor and resets various attributes."""
  escio.Write(ESC + "8")

def DECRQCRA(Pid, Pp=None, rect=None):
  """Compute the checksum (16-bit sum of ordinals) in a rectangle."""
  AssertVTLevel(4, "DECRQCRA")

  params = [Pid]

  if Pp is not None:
    params += [Pp]
  elif Pp is None and rect is not None:
    params += [""]

  if rect is not None:
    params.extend(rect.params())

  escio.WriteCSI(params=params, intermediate='*', final='y', requestsReport=True)

def DECRQM(mode, DEC):
  """Requests if a mode is set or not."""
  AssertVTLevel(3, "DECRQM")
  if DEC:
    escio.WriteCSI(params=[mode], intermediate='$', prefix='?', final='p')
  else:
    escio.WriteCSI(params=[mode], intermediate='$', final='p')

def DECRQSS(Pt):
  AssertVTLevel(3, "DECRQSS")
  escio.WriteDCS("$q", Pt)

def DECRESET(Pm):
  """Reset the parameter |Pm|."""
  escio.WriteCSI(params=[Pm], prefix='?', final='l')

def DECSACE(Ps=None):
  """Set attribute change extent"""
  AssertVTLevel(4, "DECSACE")
  escio.WriteCSI(params=[Ps], intermediate="*", final="x")

def DECSASD(Ps=None):
  """Direct output to status line if Ps is 1, to main display if 0."""
  AssertVTLevel(3, "DECSASD")
  escio.WriteCSI(params=[Ps], intermediate='$', final="}")

def DECSC():
  """Saves the cursor."""
  escio.Write(ESC + "7")

def DECSCA(Ps=None):
  """Turn on character protection if Ps is 1, off if 0."""
  AssertVTLevel(2, "DECSCA")
  escio.WriteCSI(params=[Ps], intermediate='"', final="q")

def DECSCL(level, sevenBit=None):
  """Level should be one of 61, 62, 63, or 64. sevenBit can be 0 or 1, or not
  specified."""
  if sevenBit is None:
    params = [level]
  else:
    params = [level, sevenBit]
  escio.WriteCSI(params=params, intermediate='"', final="p")

def DECSCUSR(Ps=None):
  """Set cursor style 0 through 6, or default of 1."""
  escio.WriteCSI(params=[Ps], intermediate=' ', final="q")

def DECSED(Ps=None):
  """Like ED but respects character protection."""
  escio.WriteCSI(params=[Ps], prefix='?', final="J")

def DECSEL(Ps=None):
  """Like EL but respects character protection."""
  escio.WriteCSI(params=[Ps], prefix='?', final="K")

def DECSERA(Pt, Pl, Pb, Pr):
  """Selective erase rectangle."""
  AssertVTLevel(4, "DECSERA")
  escio.WriteCSI(params=[Pt, Pl, Pb, Pr], intermediate="$", final="{")

def DECSET(Pm):
  """Set the parameter |Pm|."""
  escio.WriteCSI(params=[Pm], prefix='?', final='h')

def DECSLRM(Pl, Pr):
  """Set the left and right margins."""
  AssertVTLevel(4, "DECSLRM")
  escio.WriteCSI(params=[Pl, Pr], final='s')

def DECSMKR(Pn=None):
  """Set modifier key reporting."""
  AssertVTLevel(4, "DECSMKR")
  escio.WriteCSI(params=[Pn], intermediate="+", final="r")

def DECSNLS(Pn=None):
  """Set number of lines per screen."""
  escio.WriteCSI(params=[Pn], intermediate="*", final="|")

def DECSSDT(Pn=None):
  """Select status display type."""
  AssertVTLevel(3, "DECSSDT")
  escio.WriteCSI(params=[Pn], intermediate='$', final='~')

def DECSTBM(top=None, bottom=None):
  """Set Scrolling Region [top;bottom] (default = full size of window)."""
  escio.WriteCSI(params=[top, bottom], final='r')

def DECSTR():
  """Soft reset."""
  escio.WriteCSI(prefix='!', final='p')

def DL(Pn=None):
  """Delete |Pn| lines at the cursor. Default value is 1."""
  escio.WriteCSI(params=[Pn], final="M")

def DSR(Ps, suppressSideChannel=False):
  """Send device status request. Does not read response."""
  escio.WriteCSI(params=[Ps], requestsReport=suppressSideChannel, final='n')

def ECH(Pn=None):
  """Erase |Pn| characters starting at the cursor. Default value is 1."""
  escio.WriteCSI(params=[Pn], final="X")

def ED(Ps=None):
  """Erase characters, clearing display attributes. Works in or out of scrolling regions.

  Ps = 0 (default): From the cursor through the end of the display
  Ps = 1: From the beginning of the display through the cursor
  Ps = 2: The complete display
  """
  escio.WriteCSI(params=[Ps], final="J")

def EL(Ps=None):
  """Erase in the active line.

  Ps = 0 (default): Erase to right of cursor
  Ps = 1: Erase to left of cursor
  Ps = 2: Erase whole line
  """
  escio.WriteCSI(params=[Ps], final="K")

def EPA():
  """End protected area."""
  escio.Write(escio.EPA())

def HPA(Pn=None):
  """Position the cursor at the Pn'th column. Default value is 1."""
  escio.WriteCSI(params=[Pn], final="`")

def HPR(Pn=None):
  """Position the cursor at the Pn'th column relative to its current position.
  Default value is 1."""
  escio.WriteCSI(params=[Pn], final="a")

def HTS():
  """Set a horizontal tab stop."""
  escio.Write(escio.HTS())

def HVP(point=None, row=None, col=None):
  """ Move cursor to |point| """
  if point is None and row is None and col is None:
    escio.WriteCSI(params=[], final="H")
  elif point is None:
    if row is None:
      row = ""
    if col is None:
      escio.WriteCSI(params=[row], final="H")
    else:
      escio.WriteCSI(params=[row, col], final="H")
  else:
    escio.WriteCSI(params=[point.y(), point.x()], final="f")

def ICH(Pn=None):
  """ Insert |Pn| blanks at cursor. Cursor does not move. """
  escio.WriteCSI(params=[Pn], final="@")

def IL(Pn=None):
  """Insert |Pn| blank lines after the cursor. Default value is 1."""
  escio.WriteCSI(params=[Pn], final="L")

def IND():
  """Move cursor down one line."""
  escio.Write(escio.IND())

def ManipulateSelectionData(Pc="", Pd=None):
  params = ["52", Pc]
  if Pd is not None:
    params.append(escoding.strip_binary(Pd))
  escio.WriteOSC(params)

def NEL():
  """Index plus carriage return."""
  escio.Write(escio.NEL())

def PM():
  """Privacy message."""
  escio.Write(escio.PM())

def REP(Ps=None):
  """Repeat the preceding character |Ps| times. Undocumented default is 1."""
  escio.WriteCSI(params=[Ps], final="b")

def ResetSpecialColor(*args):
  params = ["105"]
  params.extend(args)
  escio.WriteOSC(params)

def ResetColor(c=""):
  escio.WriteOSC(["104", c])

def ResetDynamicColor(c):
  escio.WriteOSC([str(c)])

def RI():
  """Move cursor up one line."""
  escio.Write(escio.RI())

def RIS():
  """Reset."""
  escio.Write(ESC + "c")

def RM(Pm=None):
  """Reset mode."""
  escio.WriteCSI(params=[Pm], final="l")

def RM_Title(Ps1, Ps2=None):
  """Reset title mode."""
  escio.WriteCSI(params=[Ps1, Ps2], prefix=">", final="T")

def SD(Ps=None):
  """Scroll down by |Ps| lines. Default value is 1."""
  escio.WriteCSI(params=[Ps], final="T")

def SM(Pm=None):
  """Set mode."""
  escio.WriteCSI(params=[Pm], final="h")

def SM_Title(Ps1, Ps2=None):
  """Set title mode."""
  escio.WriteCSI(params=[Ps1, Ps2], prefix=">", final="t")

def SOS():
  """Start of string."""
  escio.Write(escio.SOS())

def SPA():
  """Start protected area."""
  escio.Write(escio.SPA())

def SGR(*args):
  """Select graphic rendition. Params is an array of numbers."""
  return escio.WriteCSI(params=args, final="m")

def ST():
  """String terminator."""
  escio.Write(escio.ST())

def SU(Ps=None):
  """Scroll up by |Ps| lines. Default value is 1."""
  escio.WriteCSI(params=[Ps], final="S")

def TBC(Ps=None):
  """Clear tab stop. Default arg is 0 (clear tabstop at cursor)."""
  escio.WriteCSI(params=[Ps], final="g")

def VPA(Ps=None):
  """Move to line |Ps|. Default value is 1."""
  escio.WriteCSI(params=[Ps], final="d")

def VPR(Ps=None):
  """Move down by |Ps| rows. Default value is 1."""
  escio.WriteCSI(params=[Ps], final="e")

def XTREPORTSGR(rectangle):
  """Report selected graphic rendition (XTREPORTSGR), xterm.  The response is
  an SGR sequence which contains the attributes which are common to all cells
  in a rectangle."""
  escio.WriteCSI(params=rectangle.params(),
                 intermediate='#',
                 final='|',
                 requestsReport=True)

def XTERM_RESTORE(Ps=None):
  """Restore given DEC private mode parameters."""
  escio.WriteCSI(params=[Ps], prefix="?", final="r")

def XTERM_SAVE(Ps=None):
  """Save given DEC private mode parameters."""
  escio.WriteCSI(params=[Ps], prefix="?", final="s")

def XTERM_WINOPS(Ps1=None, Ps2=None, Ps3=None):
  """Execute one of xterm's window-operations."""
  requestsReport = Ps1 in [WINOP_REPORT_WINDOW_STATE,
                           WINOP_REPORT_WINDOW_POSITION,
                           WINOP_REPORT_WINDOW_SIZE_PIXELS,
                           WINOP_REPORT_TEXT_AREA_CHARS,
                           WINOP_REPORT_SCREEN_SIZE_CHARS,
                           WINOP_REPORT_ICON_LABEL,
                           WINOP_REPORT_WINDOW_TITLE]
  escio.WriteCSI(params=[Ps1, Ps2, Ps3], final="t", requestsReport=requestsReport)

def ReverseWraparound():
  '''
  Return an appropriate reverse-wrap private mode.  Some tests will fail for
  xterm in patches 381, 392 since the extended mode was added in 383 to help
  with (rare) scripts which require the feature.  See the longer note in
  test_BS_ReverseWrapGoesToBottom.
  '''
  if escargs.args.xterm_reverse_wrap >= 383:
    return XTREVWRAP2   # since xterm 383
  return XTREVWRAP      # since xterm 380

def enable_dec_mode(Pn, Sm):
  """Enable or disable a DEC mode."""
  if Sm:
    DECSET(Pn)
  else:
    DECRESET(Pn)

def is_set_SGR(code):
  """Check if a code matches one of the sets from a list of SGR-pairs."""
  for sm, _rm in SGR_PAIRS:
    if code == sm:
      return True

  return False

def is_reset_SGR(code):
  """Check if a code matches one of the resets from a list of SGR-pairs."""
  for _sm, rm in SGR_PAIRS:
    if code == rm:
      return True

  return False

def set_all_margins(top, left, bottom, right):
  """Set the LR and TB margins."""
  DECSET(DECLRMM)
  DECSLRM(left, right)
  DECSTBM(top, bottom)
  return esctypes.Rect(left, top, right, bottom)

def reset_all_margins():
  """Reset the LR and TB margins."""
  DECRESET(DECLRMM)
  DECSTBM()
