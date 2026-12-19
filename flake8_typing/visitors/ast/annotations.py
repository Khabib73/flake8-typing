import ast

from flake8_typing import errors
from flake8_typing.logic import predicates
from flake8_typing.visitors.base import AstVisitor


class AnnotationVisitor(AstVisitor):
    def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
        node_annotation = node.annotation
        node_target = node.target
        node_value = node.value
        var_name = ast.unparse(node_target)

        if (
            predicates.is_final(node_annotation)
            and isinstance(node_value, ast.Constant)
            and node_value.value is Ellipsis
        ):
            self.add_node_error(
                node, errors.TL001.format(var_name=var_name, T="")
            )
        elif (
            isinstance(node_annotation, ast.Subscript)
            and predicates.is_final(node_annotation.value)
            and node_value is not None
        ):
            slice_node = node_annotation.slice
            if (
                isinstance(node_value, ast.Constant)
                and node_value.value is Ellipsis
            ):
                self.add_node_error(
                    node,
                    errors.TL001.format(
                        var_name=var_name, T=f"[{ast.unparse(slice_node)}]"
                    ),
                )
            else:
                self.add_node_error(
                    node, errors.TL002.format(T=ast.unparse(slice_node))
                )
