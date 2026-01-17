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
# item MODULE
# --------------------------------------------------
"""
Item model.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import List
import time


# --------------------------------------------------
# item
# --------------------------------------------------
class Item:
    def __init__(
            self,
            item_id: str,
            tags: List[str],
            popularity_score: float = 0.0,
            created_at: float | None = None,
            is_promoted: bool = False,
            is_blocked: bool = False,
            **attributes,
        ):
        self.item_id = item_id
        self.tags = tags
        self.popularity_score = popularity_score
        self.created_at = created_at or time.time()
        self.is_promoted = is_promoted
        self.is_blocked = is_blocked

        # Store arbitary custom attributes (price, rating, etc.)
        for key, value in attributes.items():
            setattr(self, key, value)
    
    def __repr__(self) -> str:
        return f"Item(item_id={self.item_id})"
