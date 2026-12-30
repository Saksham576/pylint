# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# For details: https://github.com/pylint-dev/pylint/blob/main/LICENSE
# Copyright (c) https://github.com/pylint-dev/pylint/blob/main/CONTRIBUTORS.txt

"""Tests for the docstyle extension."""

import astroid

from pylint.extensions import docstyle
from pylint.testutils import CheckerTestCase


class TestDocStringStyleChecker(CheckerTestCase):
    CHECKER_CLASS = docstyle.DocStringStyleChecker

    def test_no_file(self) -> None:
        """A module without a file (e.g. from stdin) has no line to check."""
        module = astroid.parse("'''Module docstring.'''\n")
        module.file = None
        with self.assertNoMessages():
            self.checker.visit_module(module)
