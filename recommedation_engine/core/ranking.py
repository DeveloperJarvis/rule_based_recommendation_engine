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
# ranking MODULE
# --------------------------------------------------
"""
Raking engine.
Sorts items based on computed scores.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import List, Tuple


# --------------------------------------------------
# ranking engine
# --------------------------------------------------
class RankingEngine:
    """
    Ranks scored item.
    """

    def rank(
        self,
        scored_items: List[Tuple[object, float, object]],
        top_k: int | None = None,
    ):
        """
        scored_items: [(item, score, explanation)]
        """
        ranked = sorted(
            scored_items,
            key=lambda x: x[1],
            reverse=True,
        )

        if top_k is not None:
            return ranked[:top_k]

        return ranked
