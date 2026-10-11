class ChecksumException(Exception):
  def __init__(self, points, actual, expected):
    message = "Checksum failed at the following locations:\n%s\nActual:\n%s\n\nExpected:\n%s" % (
        "\n".join(list(map(str, points))),
        "\n".join(actual),
        "\n".join(expected))
    super().__init__(message)

class BadResponse(Exception):
  def __init__(self, actual, expected):
    message = "Bad response from server. Expected '%s' but got '%s'" % (expected, actual)
    super().__init__(message)

class GraphicRenditionException(Exception):
  def __init__(self, point, actual, wanted, unwanted):
    message = "Graphic rendition failed at %s.\nActual: %s\nWanted: %s\nUnwanted: %s" % (
        str(point), str(actual), str(wanted), str(unwanted))
    super().__init__(message)

class SGRInRectException(Exception):
  def __init__(self, points, actual, expected):
    message = "SGR matches failed at the following locations:\n%s\nActual:\n%s\n\nExpected:\n%s" % (
        "\n".join(list(map(str, points))),
        "\n".join(actual),
        "\n".join(expected))
    super().__init__(message)

class TestFailure(Exception):
  def __init__(self, actual, expected, details=None):
    message = "Test failed: expected '%s' but got '%s'" % (str(expected), str(actual))
    if details is not None:
      message += ". " + details
    super().__init__(message)

class InternalError(Exception):
  def __init__(self, message):
    super().__init__(message)

class KnownBug(Exception):
  def __init__(self, reason):
    super().__init__(reason)

class BrokenTest(Exception):
  def __init__(self, reason):
    super().__init__(reason)

class InsufficientVTLevel(Exception):
  def __init__(self, actualLevel, minimumLevel):
    reason = "Terminal implements VT level %d but %d is needed." % (
        actualLevel, minimumLevel)
    super().__init__(reason)

class Point():
  def __init__(self, x, y):
    self._x = x
    self._y = y

  def __str__(self):
    return "Point(x=%d, y=%d)" % (self._x, self._y)

  def x(self):
    return self._x

  def y(self):
    return self._y

  def __eq__(self, other):
    if isinstance(other, self.__class__):
      return self.__dict__ == other.__dict__
    return False

  def __ne__(self, other):
    return not self.__eq__(other)

  def __hash__(self):
    return hash((self.__dict__))


class Size():
  def __init__(self, width, height):
    self._width = width
    self._height = height

  def __str__(self):
    return "Size(width=%d, height=%d)" % (self._width, self._height)

  def width(self):
    return self._width

  def height(self):
    return self._height

  def __eq__(self, other):
    if isinstance(other, self.__class__):
      return self.__dict__ == other.__dict__
    return False

  def __ne__(self, other):
    return not self.__eq__(other)

  def __hash__(self):
    return hash((self.__dict__))

class Rect():
  def __init__(self, left = 0, top = 0, right = 0, bottom = 0):
    self._left = left
    self._top = top
    self._right = right
    self._bottom = bottom

  def __str__(self):
    return "Rect(left=%d, top=%d, right=%d, bottom=%d)" % (
        self._left, self._top, self._right, self._bottom)

  def left(self):
    return self._left

  def top(self):
    return self._top

  def right(self):
    return self._right

  def bottom(self):
    return self._bottom

  def width(self):
    return self._right - self._left + 1

  def height(self):
    return self._bottom - self._top + 1

  def params(self):
    return [self._top, self._left, self._bottom, self._right]

  def points(self):
    y = self._top
    while y <= self._bottom:
      x = self._left
      while x <= self._right:
        yield Point(x, y)
        x += 1
      y += 1

  def empty(self):
    return self.left() > self.right() or self.top() > self.bottom()

  def contains(self, other):

    if isinstance(other, self.__class__):
      return other.empty() or self.left() <= other.left() and self.right() >= other.right() and self.top() <= other.top() and self.bottom() >= other.bottom()
    if isinstance(other, Point):
      return other.x() >= self.left() and other.x() <= self.right() and other.y() >= self.top() and other.y() <= self.bottom()
    return False

class CellStream():
  """A stream of cells for DEC rectangle operations in DECSACE 1 mode."""

  def __init__(self, bounds, left=0, top=0, right=-1, bottom=-1):
    self._bounds = bounds
    self._left = left
    self._top = top
    self._right = right
    self._bottom = bottom

  def __str__(self):
    return "CellStream(bounds=%s left=%d, top=%d, right=%d, bottom=%d)" % (
        str(self._bounds), self._left, self._top, self._right, self._bottom)

  def bounds(self):
    return self._bounds

  def left(self):
    return self._left

  def top(self):
    return self._top

  def right(self):
    return self._right

  def bottom(self):
    return self._bottom

  def width(self):
    return self._bounds.width() if self._top != self._bottom else self._right - self._left + 1

  def height(self):
    return self._bottom - self._top + 1

  def params(self):
    return [self._top, self._left, self._bottom, self._right]

  def points(self):
    for p in self._bounds.points():
      if self.contains(p):
        yield p

  def empty(self):
    """Check if the rectangle is empty."""
    return self._bounds.empty() or self.left() > self.right() or self.top() > self.bottom()

  def contains(self, other):
    """Check if the parameter 'other' is within the rectangle bounds."""
    result = False

    if isinstance(other, Point):
      if not self._bounds.contains(other):
        result = False
      elif other.y() < self._top or other.y() > self._bottom:
        result = False
      elif other.y() == self._top and other.x() < self._left:
        result = False
      elif other.y() == self._bottom and other.x() > self._right:
        result = False
      else:
        result = True

    elif isinstance(other, ( Rect, (other, self.__class__) ) ):
      result = True
      for p in other.points():
        if not self.contains(p):
          result = False
          break

    return result
