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
# test_ranking MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from recommedation_engine.core.ranking import RankingEngine


def test_ranking_engine_orders_by_score():
    ranking = RankingEngine()

    items = [
        ("a", 1.0, None),
        ("b", 3.0, None),
        ("c", 2.0, None),
    ]

    ranked = ranking.rank(items)

    assert ranked[0][0] == "b"
    assert ranked[1][0] == "c"
    assert ranked[2][0] == "a"


def test_ranking_engine_top_k():
    ranking = RankingEngine()

    items = [
        ("a", 1.0, None),
        ("b", 3.0, None),
        ("c", 2.0, None),
    ]

    ranked = ranking.rank(items, top_k=2)
    assert len(ranked) == 2
