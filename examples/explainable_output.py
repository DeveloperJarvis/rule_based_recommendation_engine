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
# explainable_output MODULE
# --------------------------------------------------
"""
Explainable recommendation example.

Demostrates:
- Per-item explanations
- Audit logging
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
from recommedation_engine import RecommendationEngine
from recommedation_engine.models import User, Item, Context


def main():
    user = User(
        user_id="audit_user",
        preferences=["news", "tech"],
    )

    items = [
        Item(item_id="n1", tags=["news"], popularity_score=0.9),
        Item(item_id="t1", tags=["tech"], popularity_score=0.8),
        Item(item_id="s1", tags=["sports"], popularity_score=0.7),
    ]

    context = Context(
        recent_items=[],
        recent_tags=[],
    )

    engine = RecommendationEngine()

    results = engine.recommend(
        user=user,
        items=items,
        context=context,
        top_k=3,
        explain=True,
    )

    print("Explainable recommendations:")
    for r in results:
        explanation = r["explanation"]
        print(f"\nItem: {r['item'].item_id}")
        print(f"Score {explanation['total_score']:.3f}")
        print("Explanation:")
        for entry in explanation["details"]:
            print(
                f"  - {entry['rule']}: "
                f"raw={entry['score']}, "
                f"weight={entry['weight']}, "
                f"contribution={entry['contribution']}"
            )


if __name__ == "__main__":
    main()
