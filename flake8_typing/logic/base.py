import ast
from collections.abc import Container


def is_object(
    node: ast.AST | None, name: str, *, from_: Container[str]
) -> bool:
    """Determine whether `node` is an ast representation of `name`.

    Return True if `node` is either:
    1). Of shape `ast.Name(id=<name>)`, or;
    2). Of shape `ast.Attribute(value=ast.Name(id=<parent>), attr=<name>)`,
        where <parent> is a string that can be found within the `from_` collection of
        strings.

    >>> _is_AsyncIterator = partial(_is_object, name="AsyncIterator", from_=_TYPING_OR_COLLECTIONS_ABC)
    >>> _is_AsyncIterator(_ast_node_for("AsyncIterator"))
    True
    >>> _is_AsyncIterator(_ast_node_for("typing.AsyncIterator"))
    True
    >>> _is_AsyncIterator(_ast_node_for("typing_extensions.AsyncIterator"))
    True
    >>> _is_AsyncIterator(_ast_node_for("collections.abc.AsyncIterator"))
    True
    """
    match node:
        case ast.Name(id):
            return id == name
        case ast.Attribute(value=ast.Name(id), attr=attr):
            return attr == name and id in from_
        case ast.Attribute(
            value=ast.Attribute(value=ast.Name(id), attr=inner_attr), attr=attr
        ):
            return attr == name and f"{id}.{inner_attr}" in from_
        case _:
            return False
