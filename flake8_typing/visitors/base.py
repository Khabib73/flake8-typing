import ast
from abc import ABC, abstractmethod
from typing import NamedTuple, Protocol


class _PositionedNode(Protocol):
    lineno: int
    col_offset: int


class Error(NamedTuple):
    """A single problem found by a visitor."""

    line: int
    col: int
    message: str


class BaseVisitor(ABC):
    """Base class for all visitors.

    Provides a shared ``errors`` container and stores the parsed ``tree``,
    so concrete visitors don't have to repeat this boilerplate.
    """

    def __init__(self, tree: ast.AST) -> None:
        super().__init__()
        self.tree = tree
        self.errors: list[Error] = []

    def add_error(self, line: int, col: int, msg: str) -> None:
        "Add error in errors list."
        self.errors.append(Error(line, col, msg))

    @abstractmethod
    def run(self) -> None:
        """Run the visitor and fill :attr:`errors` with found problems."""
        raise NotImplementedError


class AstVisitor(BaseVisitor, ast.NodeVisitor):
    """Base for AST-based visitors.

    Mixes in :class:`ast.NodeVisitor` and provides a default :meth:`run`
    that walks the tree, so concrete visitors only implement ``visit_*``
    handlers.
    """

    def run(self) -> None:
        self.visit(self.tree)

    def add_node_error(self, node: _PositionedNode, msg: str) -> None:
        self.add_error(node.lineno, node.col_offset, msg)
