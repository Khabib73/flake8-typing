from functools import partial

from flake8_typing.constants import TYPING_MODULES
from flake8_typing.logic.base import is_object

is_final = partial(is_object, name="Final", from_=TYPING_MODULES)
