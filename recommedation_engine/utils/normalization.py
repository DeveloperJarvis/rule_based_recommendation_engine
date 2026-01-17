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
# normalization MODULE
# --------------------------------------------------
"""
Score normalization utilities.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from recommedation_engine.config.defaults import (
    MIN_SCORE,
    MAX_SCORE,
)

def min_max_normalize(
        value: float,
        min_value: float,
        max_value: float,
        target_min: float = MIN_SCORE,
        target_max: float = MAX_SCORE,
    ) -> float:
    """
    Normalize a value to a target range using Min-Max scaling.
    """
    if max_value == min_value:
        return target_min
    
    normalized = (
        (value - min_value) / (max_value - min_value)
    ) * (target_max -target_min) + target_min

    return normalized


def clamp_score(
        score: float,
        min_score: float = MIN_SCORE,
        max_score: float = MAX_SCORE,
    ) -> float:
    """
    Clamp a score within allowed bounds.
    """
    return max(min(score, max_score), min_score)
