import escargs
import esctypes

from esccmd import DECSET, DECRESET
from esccmd import DECLRMM, DECSLRM, DECSTBM

def set_all(top, left, bottom, right):
  """Set the LR and TB margins."""
  DECSET(DECLRMM)
  DECSLRM(left, right)
  DECSTBM(top, bottom)
  return esctypes.Rect(left, top, right, bottom)

def reset_all():
  """Reset the LR and TB margins."""
  DECRESET(DECLRMM)
  DECSTBM()

def lr_with_cr(point, bounds):
  """Given column and left-margin values, compute resulting column after
  a carriage-return as the first column or the left-margin depending upon
  the margin-opts setting."""
  col = point.x()
  row = point.y()
  if escargs.args.xterm_margin_opts & 1:
    if ((escargs.args.xterm_margin_opts & 4) or
        (bounds.bottom() == 0) or
        (row >= bounds.top() and row <= bounds.bottom())):
      if (escargs.args.xterm_margin_opts & 2) and (col > bounds.right()):
        col = 1
      else:
        col = bounds.left()
    else:
      col = 1
  else:
    col = 1
  return col
