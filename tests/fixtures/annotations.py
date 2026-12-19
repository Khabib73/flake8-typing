from typing import Final
import typing

x: Final = ...  # TL001 "..." is redundant as a value for "Final"; write "x: Final" instead
y: Final[int] = ...  # TL001 "..." is redundant as a value for "Final"; write "y: Final[int]" instead
x: Final[int] = 21  # TL002 Use "Final" instead of "Final[int]" when a value is given
with_typing: typing.Final[list[str]] = ...  # TL001 "..." is redundant as a value for "Final"; write "with_typing: Final[list[str]]" instead
