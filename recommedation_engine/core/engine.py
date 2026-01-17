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
# engine MODULE
# --------------------------------------------------
"""
High-level recommendation engine.
Public-facing orchestrator.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import Iterable
from recommedation_engine.core.pipeline import RecommendationPipeline
from recommedation_engine.core.scoring import ScoringEngine
from recommedation_engine.core.ranking import RankingEngine
from recommedation_engine.rules import (
    PreferenceRule,
    PopularityRule,
    FreshnessRule,
    DiversityRule,
    BusinessRule,
)
from recommedation_engine.explainability.audit import AuditLog


# --------------------------------------------------
# recommendation engine
# --------------------------------------------------
class RecommendationEngine:
    """
    Main entry point for generating recommendations.
    """

    def __init__(self):
        self.rules = [
            (PreferenceRule(), 1.0),
            (PopularityRule(), 0.5),
            (FreshnessRule(), 0.3),
            (DiversityRule(), 1.0),
            (BusinessRule(), 1.5),
        ]

        self.scoring_engine = ScoringEngine(self.rules)
        self.ranking_engine = RankingEngine()
        self.pipeline = RecommendationPipeline(
            self.scoring_engine,
            self.ranking_engine,
        )
        self.audit_log = AuditLog()
    
    def recommend(
            self,
            user,
            items: Iterable,
            context,
            top_k: int = 10,
            explain: bool = False,
    ):
        """
        Generate recommendations.
        """
        ranked = self.pipeline.run(
            user=user,
            items=items,
            context=context,
            top_k=top_k,
        )

        results = []

        for item, score, explanation in ranked:
            if explain:
                self.audit_log.record(
                    user_id=user.user_id,
                    item_id=item.item_id,
                    explanation=explanation.to_dict(),
                )
                results.append({
                    "item": item,
                    "score": score,
                    "explanation": explanation.to_dict(),
                })
            else:
                results.append(item)
        return results
