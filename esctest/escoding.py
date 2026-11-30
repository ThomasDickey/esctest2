''' workaround for Python encoding-related regressions '''
import sys
import escargs
import esclog

def can_fold_7bits():
  if (escargs.args.options is not None and
      escargs.ECMA48_SECTION9 in escargs.args.options):
    return True
  return False

def show_binary(s):
  ''' convert a sequence of bytes into terminfo-style string '''
  result = []
  for _idx, ch in enumerate(s):
    if ch == 0x1b:
      result.append('\\')
      result.append('E')
    elif ch == '\\':
      result.append('\\')
      result.append('\\')
    elif ch < 32:
      result.append('^')
      result.append(ch + 64)
    elif ch == 127:
      result.append('^')
      result.append('?')
    elif ch > 127:
      result.append('\\')
      for dc in f"{ch:o}":
        result.append(dc)
    else:
      result.append(chr(ch))
  return "".join(map(str, result))

def fold_lowers(s):
  ''' convert bytes in 160..254 to 32..126 '''
  result = [0] * len(s)
  for _idx, ch in enumerate(s):
    if ch >= 160 and ch <= 254:
      result[_idx] = ch - 128
    else:
      result[_idx] = ch
  return bytes(result)

def fold_uppers(s):
  ''' convert bytes in 32..126 to 160..254 '''
  result = [0] * len(s)
  for _idx, ch in enumerate(s):
    if ch >= 32 and ch <= 126:
      result[_idx] = ch + 128
    else:
      result[_idx] = ch
  return bytes(result)

def to_binary_control(s):
  ''' convert control string to bytes '''
  result = s
  if sys.version_info >= (3, 0):
    result = s.encode('latin-1')
    if can_fold_7bits():
      esclog.LogDebug("to_binary " + show_binary(result))
      update = fold_uppers(result)
      esclog.LogDebug("==>  ==>  " + show_binary(update))
      verify = fold_lowers(update)
      esclog.LogDebug("==>  ==>  " + show_binary(verify))
      result = update
  return result

def to_binary_literal(s):
  ''' convert literal string to bytes '''
  result = s
  if sys.version_info >= (3, 0):
    result = s.encode('latin-1')
  return result

def to_string(s):
  ''' convert bytes to str '''
  result = s
  if sys.version_info >= (3, 0):
    result = s.decode('latin-1')
  return result

def strip_binary(s):
  '''strip "b'" prefix from string representing binary bytes'''
  result = s
  if sys.version_info >= (3, 0):
    t = repr(s)
    if "b'" in t:
      result = t[2:]
  return result
