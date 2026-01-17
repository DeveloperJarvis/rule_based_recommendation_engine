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
# custom_rules MODULE
# --------------------------------------------------
"""
Custom rules example.

Demonstrates:
- Injecting custom rules
- Custom rule weights
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from recommedation_engine.core.engine import RecommendationEngine
from recommedation_engine.core.scoring import ScoringEngine
from recommedation_engine.core.pipeline import RecommendationPipeline
from recommedation_engine.core.ranking import RankingEngine
from recommedation_engine.rules.base import Rule
from recommedation_engine.models import User, Item, Context


# --------------------------------------------------
# price sensitivity rule
# --------------------------------------------------
class PriceSensitivityRule(Rule):
    """
    Penalizes expensive items.
    """

    name = "price_sensitivity"

    def score(self, user, item, context) -> float:
        if getattr(item, "price", None) is None:
            return 0.0
        return -item.price / 1000.0


def main():
    user = User(
        user_id="u42",
        preferences=["electronics"],
    )

    items = [
        Item(item_id="p1", tags=["electronics"], popularity_score=0.9, price=1200),
        Item(item_id="p2", tags=["electronics"], popularity_score=0.7, price=400),
        Item(item_id="p3", tags=["electronics"], popularity_score=0.5, price=200),
    ]

    context = Context()

    # Custom rule set
    rules = [
        (PriceSensitivityRule(), 1.0),
    ]

    scoring = ScoringEngine(rules)
    ranking = RankingEngine()
    pipeline = RecommendationPipeline(scoring, ranking)

    engine = RecommendationEngine()
    engine.pipeline = pipeline

    results = engine.recommend(
        user=user,
        items=items,
        context=context,
        top_k=3,
    )

    print("Recommendations with custom rule:")
    for item in results:
        print(f"- {item.item_id} (price={item.price})")


if __name__ == "__main__":
    main()
