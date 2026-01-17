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
# <MODULE_NAME> MODULE
# --------------------------------------------------
"""
CLI Entry Point
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import argparse
from recommedation_engine.core import RecommendationEngine
from recommedation_engine.models import User, Item, Context


def parse_args():
    parser = argparse.ArgumentParser(
        description="Rule-Based Recommendation Engine CLI"
    )
    parser.add_argument(
        "--user-id",
        type=str,
        required=True,
        help="User ID for generating recommendations",
    )
    parser.add_argument(
        "--top-n",
        type=int,
        default=10,
        help="Number of top recommendations to return",
    )
    return parser.parse_args()


def main():
    engine = RecommendationEngine()

    args = parse_args()
    # Build user object from CLI
    user = User(user_id=args.user_id)

    # Exmaple static items (or could be loaded from CSV/DB)
    items = [
        Item(item_id="i1", tags=["tech"], popularity_score=0.9),
        Item(item_id="i2", tags=["fashion"], popularity_score=0.6),
        Item(item_id="i3", tags=["books"], popularity_score=0.8),
        Item(item_id="i4", tags=["sports"], popularity_score=0.7),
    ]

    # Empty context for now
    context = Context()

    recommendations = engine.recommend(
        user=user,
        items=items,
        context=context,
        top_k=args.top_n,
    )

    print(f"\n Top {args.top_n} recommendations for "
          f"user '{args.user_id}':\n")
    for i, item in enumerate(recommendations, 1):
        print(f"{i}. {item}")


if __name__ == "__main__":
    main()
