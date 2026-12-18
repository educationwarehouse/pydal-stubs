import threading
from collections.abc import Callable
from typing import Any

GLOBAL_LOCKER: threading.RLock
THREAD_LOCAL: threading.local

# runtime: `DEFAULT = lambda: None`, used purely as a unique sentinel.
DEFAULT: Callable[[], None]

def IDENTITY[T](x: T) -> T: ...
def OR(a: Any, b: Any) -> Any: ...
def AND(a: Any, b: Any) -> Any: ...
