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
# scoring MODULE
# --------------------------------------------------
"""
Scoring engine.
Applies rules to user-item pairs and produces explainable scores.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import List, Tuple
from recommedation_engine.rules.base import Rule
from recommedation_engine.explainability.explanation import Explanation


# --------------------------------------------------
# scoring engine
# --------------------------------------------------
class ScoringEngine:
    """
    Applies scoring rules to items.
    """

    def __init__(self, rules: List[Tuple[Rule, float]]):
        """
        rules: list of (rule, weight)
        """
        self.rules = rules
    
    def score(self, user, item, context):
        """
        Compute total score and explanation for an item.
        """
        explanation = Explanation()
        total_score = 0.0

        for rule, weight in self.rules:
            raw = rule.score(user, item, context)
            weighted = raw * weight
            total_score += weighted

            explanation.add(
                rule_name=rule.name,
                score=raw,
                weight=weight
            )
        
        return total_score, explanation
