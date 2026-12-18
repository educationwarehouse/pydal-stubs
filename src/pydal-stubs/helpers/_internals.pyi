from collections.abc import Callable
from typing import Any, TypeVar

# pyDAL annotates the decorator as `Callable[[Type], Type]`, which erases every registered class
# (SQLDialect, PostgresDialect, ...) to a plain `type`. It returns the class unchanged, so keep its type.
_C = TypeVar("_C", bound=type[Any])

class Dispatcher:
    namespace: str
    _registry_: dict[type[Any], type[Any]]
    def __init__(self, namespace: str | None = None) -> None: ...
    def register_for(self, target: type[Any]) -> Callable[[_C], _C]: ...
    def get_for(self, obj: Any) -> Any: ...
