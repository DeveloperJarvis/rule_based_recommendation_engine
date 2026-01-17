# --------------------------------------------------
# -*- Python -*- Compatibility Header
#
# Copyright (C) 2023 Developer Jarvis (Pen Name)
#
# This file is part of the Rule-Based Recommendation Engine Library. This library is free
# software; you can redistribute it and/or modify it under the
# terms of the GNU General Public License as published by the
# Free Software Foundation; either version 3, or (at your option)
# any later version.
#
# This program is distributed in the hope that it will be useful,
# but WITHOUT ANY WARRANTY; without even the implied warranty of
# MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
# GNU General Public License for more details.
#
# You should have received a copy of the GNU General Public License
# along with this program. If not, see <https://www.gnu.org/licenses/>.
#
# SPDX-License-Identifier: GPL-3.0-or-later
#
# Rule-Based Recommendation Engine - Build a recommendation engine using heuristics and scoring rules
#                       Skills: algorithms, data structures, decision logic
#
# Author: Developer Jarvis (Pen Name)
# Contact: https://github.com/DeveloperJarvis
#
# --------------------------------------------------

# --------------------------------------------------
# validators MODULE
# --------------------------------------------------
"""
Validation utilities for engine inputs.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------


def validate_user(user) -> None:
    """
    Validate user object or identifier.
    """
    if user is None:
        raise ValueError("User must not be None")


def validate_item(item) -> None:
    """
    Validate item object.
    """
    if item is None:
        raise ValueError("Item must not be None")


def validate_score(score: float) -> None:
    """
    Validate scoring output.
    """
    if not isinstance(score, (int, float)):
        raise TypeError("Score must be numeric")
