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
# test_scoring MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from recommedation_engine.core.scoring import ScoringEngine
from recommedation_engine.rules.preference import PreferenceRule
from recommedation_engine.models import User, Item, Context


def test_scoring_engine_returns_score_and_explanation():
    rule = PreferenceRule()
    engine = ScoringEngine([(rule, 1.0)])

    user = User("u1", preferences=["tech"])
    item = Item("i1", tags=["tech"])
    context = Context()

    score, explanation = engine.score(user, item, context)

    assert isinstance(score, float)
    assert explanation is not None
    assert explanation.to_dict()["total_score"] == score
