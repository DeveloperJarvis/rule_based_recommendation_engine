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
# test_engine MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
import pytest
from recommedation_engine.core.engine import RecommendationEngine
from recommedation_engine.models import User, Item, Context


def test_engine_initialization():
    engine = RecommendationEngine()
    assert engine.pipeline is not None
    assert engine.scoring_engine is not None
    assert engine.ranking_engine is not None


def test_engine_recommend_basic():
    engine = RecommendationEngine()

    user = User(user_id="u1", preferences=["tech"])
    items = [
        Item(item_id="i1", tags=["tech"], popularity_score=0.9),
        Item(item_id="i2", tags=["sports"], popularity_score=0.5),
    ]
    context = Context()

    results = engine.recommend(
        user=user,
        items=items,
        context=context,
        top_k=1,
    )

    assert len(results) == 1
    assert results[0].item_id == "i1"
