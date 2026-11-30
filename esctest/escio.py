"""This is a collection of useful I/O functions for testing escape sequences."""

import os
import select
import sys
import termios
import tty

from esc import ESC, BEL
import escargs
from esclog import LogDebug
import esctypes
import escoding

stdin_fd = None
stdout_fd = None
gSideChannel = None
use8BitControls = False

def Init():
  """Initialize the connection."""

  global stdout_fd
  global stdin_fd

  stdout_fd = os.fdopen(sys.stdout.fileno(), 'wb', 0)
  stdin_fd = os.fdopen(sys.stdin.fileno(), 'rb', 0)
  tty.setraw(stdin_fd)

def Shutdown():
  """Tear down the connection."""
  tty.setcbreak(stdin_fd)

def Write(s, sideChannelOk=True):
  """Low-level write to the terminal, while writing the same data to a debugging "side-channel" file."""
  encoded = escoding.to_binary_literal(s)
  if sideChannelOk and gSideChannel is not None:
    gSideChannel.write(encoded)
  stdout_fd.write(encoded)

def WriteControl(s, sideChannelOk=True):
  """Low-level write to the terminal, while writing the same data to a debugging "side-channel" file."""
  encoded = escoding.to_binary_control(s)
  if sideChannelOk and gSideChannel is not None:
    gSideChannel.write(encoded)
  stdout_fd.write(encoded)

def SetSideChannel(filename):
  """Open a side-channel if a filename is given, otherwise close it."""
  global gSideChannel
  if filename is None:
    if gSideChannel:
      gSideChannel.close()
      gSideChannel = None
  else:
    gSideChannel = open(filename, "wb") # pylint: disable=consider-using-with

# Tests/conversion of C1 (8-Bit) Control Characters

def Is7BitControl(c):
  """Test if a character string is a 7-bit control."""
  if len(c) == 2 and c.startswith(ESC):
    return 1
  return 0

def Is8BitControl(c):
  """Test if a character string is an 8-bit control."""
  if len(c) == 1 and ord(c) >= 0x80 and ord(c) <= 0x9f:
    return 1
  return 0

def CmdChar(c):
  """Convert a control character to 7-bit form or 8-bit."""
  if c < 0x20 or use8BitControls:
    return chr(c)
  return ESC + chr(c - 0x40)

# C1 (8-Bit) Control Characters

def IND():
  """Returns IND."""
  return CmdChar(0x84)

def NEL():
  """Returns NEL."""
  return CmdChar(0x85)

def HTS():
  """Returns HTS."""
  return CmdChar(0x88)

def RI():
  """Returns RI."""
  return CmdChar(0x8d)

def SS2():
  """Returns SS2."""
  return CmdChar(0x8e)

def SS3():
  """Returns SS3."""
  return CmdChar(0x8f)

def DCS():
  """Returns DCS."""
  return CmdChar(0x90)

def SPA():
  """Returns SPA."""
  return CmdChar(0x96)

def EPA():
  """Returns EPA."""
  return CmdChar(0x97)

def SOS():
  """Returns SOS."""
  return CmdChar(0x98)

def DECID():
  """Returns DECID."""
  return CmdChar(0x9a)

def CSI():
  """Returns CSI."""
  return CmdChar(0x9b)

def ST():
  """Returns ST."""
  return CmdChar(0x9c)

def OSC():
  """Returns OSC."""
  return CmdChar(0x9d)

def PM():
  """Returns PM."""
  return CmdChar(0x9e)

def APC():
  """Returns APC."""
  return CmdChar(0x9f)

# I/O functions for C1 (8-Bit) Control Characters

def WriteAPC(params, bel=False, requestsReport=False):
  """Write an APC control string to the terminal."""
  str_params = list(map(str, params))
  if bel:
    terminator = BEL
  else:
    terminator = ST()
  sequence = APC() + "".join(str_params) + terminator
  LogDebug("Send sequence: " + sequence.replace(ESC, "<ESC>"))
  WriteControl(sequence, sideChannelOk=not requestsReport)

def WriteOSC(params, bel=False, requestsReport=False):
  """Write an OSC control string to the terminal."""
  str_params = list(map(str, params))
  joined_params = ";".join(str_params)
  if bel:
    terminator = BEL
  else:
    terminator = ST()
  sequence = OSC() + joined_params + terminator
  LogDebug("Send sequence: " + sequence.replace(ESC, "<ESC>"))
  WriteControl(sequence, sideChannelOk=not requestsReport)

def WriteDCS(introducer, params):
  """Write a DCS control string to the terminal."""
  WriteControl(DCS() + introducer + params + ST())

def StringifyCSIsubParam(param):
  """Convert a CSI subparameter list to string."""
  if param is None:
    return ""
  if type(param) is list:
    return ":".join(map(StringifyCSIsubParam, param))
  return str(param)

def StringifyCSIParam(param):
  """Reverse DestringifyCSIParam, creating a list for WriteCSI."""
  if param is None:
    return ""
  if type(param) is list:
    return ";".join(map(StringifyCSIsubParam, param))
  return str(param)

def DestringifyCSIParam(param):
  """Convert a list of CSI parameters (which may have subparameters as nested lists) to a string."""
  if len(param) == 0:
    return None
  if ':' in param:
    subparams = param.split(":")
    return list(map(DestringifyCSIParam, subparams))
  return int(param)

def WriteCSI(prefix="", params=[], intermediate="", final="", requestsReport=False):
  """Write a CSI code ending with |final| and returns an array of parameters. """
  if len(final) == 0:
    raise esctypes.InternalError("final must not be empty")
  str_params = list(map(StringifyCSIParam, params))

  # Remove trailing empty args
  while len(str_params) > 0 and str_params[-1] == "":
    str_params = str_params[:-1]

  joined_params = ";".join(str_params)
  sequence = CSI() + prefix + joined_params + intermediate + final
  LogDebug("Send sequence: " + sequence.replace(ESC, "<ESC>"))
  WriteControl(sequence, sideChannelOk=not requestsReport)

  return list(map(lambda x: x, params))

def ReadOrDie(e):
  """Read a character, asserting that it matches the given parameter."""
  c = read(1)
  AssertCharsEqual(c, e)

def AssertCharsEqual(c, e):
  """Perform the assertion needed in ReadOrDie and ReadCSI."""
  if c != e:
    raise esctypes.InternalError("Read %c (0x%02x), expected %c (0x%02x)" % (c, ord(c), e, ord(e)))

def ReadOSC(expected_prefix):
  """Read an OSC code starting with |expected_prefix|."""
  ReadOrDie(ESC)
  ReadOrDie(']')
  for c in expected_prefix:
    ReadOrDie(c)
  s = ""
  while not s.endswith(ST()):
    c = read(1)
    s += c
  return s[:-2]

def ReadCSI(expected_final, expected_prefix=None):
  """Read a CSI code ending with |expected_final| and returns an array of parameters. """

  c = read(1)
  if c == ESC:
    ReadOrDie('[')
  elif ord(c) != 0x9b:
    raise esctypes.InternalError("Read %c (0x%02x), expected CSI" % (c, ord(c)))

  params = []
  current_param = ""

  c = read(1)
  if not c.isdigit() and c != ';':
    if c == expected_prefix:
      c = read(1)
    else:
      raise esctypes.InternalError("Unexpected character 0x%02x" % ord(c))

  while True:
    if c == ";":
      params.append(DestringifyCSIParam(current_param))
      current_param = ""
    elif '0' <= c <= '9' or c == ':':
      current_param += c
    else:
      # Read all the final characters, asserting they match.
      while True:
        AssertCharsEqual(c, expected_final[0])
        expected_final = expected_final[1:]
        if len(expected_final) > 0:
          c = read(1)
        else:
          break

      if current_param == "":
        params.append(None)
      else:
        params.append(DestringifyCSIParam(current_param))
      break
    c = read(1)
  LogDebug("ReadCSI parameters: " + StringifyCSIParam(params))
  return params

def ReadDCS():
  """ Read a DCS code. Returns the characters between DCS and ST. """
  p = read(1)
  if p == ESC:
    ReadOrDie("P")
    p += "P"
  elif ord(p) == 0x90:
    p = "<DCS>"
  else:
    raise esctypes.InternalError("Read %c (0x%02x), expected DCS" % (p, ord(p)))

  result = ""
  while not result.endswith(ST()):
    c = read(1)
    result += c
  LogDebug("Read response: " + (p + result).replace(ESC, "<ESC>"))
  if result.endswith(chr(0x9c)):
    return result[:-1]
  return result[:-2]

def read(n):
  """Try to read n bytes. Times out if it takes more than 1
  second to read any given byte."""
  s = ""
  f = sys.stdin.fileno()
  for _ in range(n):
    r, _w, _e = select.select([f], [], [], escargs.args.timeout)
    if f not in r:
      raise esctypes.InternalError("Timeout waiting to read.")
    s += escoding.to_string(os.read(f, 1))
  return s

def IoFlush():
  """Flush (discard) pending input."""
  termios.tcflush(sys.stdin, termios.TCIOFLUSH)
