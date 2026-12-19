import ast
from collections.abc import Generator
from typing import ClassVar, Sequence, TypeAlias

from flake8_typing.presets import refactoring
from flake8_typing.visitors.base import BaseVisitor

_VisitorType: TypeAlias = type[BaseVisitor]


class Checker:

    _visitor_types: ClassVar[Sequence[_VisitorType]] = (
        *refactoring.PRESET,  # noqa: WPS356
    )

    def __init__(self, tree: ast.AST) -> None:
        self.tree = tree
        self._visitors = [visitor(tree) for visitor in self._visitor_types]

    def run(self) -> Generator[tuple[int, int, str, type], None, None]:
        for visitor in self._visitors:
            visitor.run()
            for line, col, msg in visitor.errors:
                yield (line, col, msg, type(self))
