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
# pipeline MODULE
# --------------------------------------------------
"""
Recommendation pipeline.
Connects scoring and raking stages.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from typing import Iterable
from recommedation_engine.core.scoring import ScoringEngine
from recommedation_engine.core.ranking import RankingEngine


# --------------------------------------------------
# recommendation pipeline
# --------------------------------------------------
class RecommendationPipeline:
    """
    End-to-end recommendation pipeline.
    """

    def __init__(
            self,
            scoring_engine: ScoringEngine,
            ranking_engine: RankingEngine,
        ):
        self.scoring_engine = scoring_engine
        self.ranking_engine = ranking_engine
    
    def run(
        self,
        user,
        items: Iterable,
        context,
        top_k: int | None = None,
    ):
        """
        Run full recommendation pipeline.
        """
        scored = []

        for item in items:
            score, explanation = self.scoring_engine.score(
                user, item, context
            )
            scored.append((item, score, explanation))
        
        return self.ranking_engine.rank(scored, top_k)
