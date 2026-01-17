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
# test_rules MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from recommedation_engine.rules import (
    PreferenceRule,
    PopularityRule,
    FreshnessRule,
    DiversityRule,
    BusinessRule,
)
from recommedation_engine.models import User, Item, Context
import time


def test_preference_rule():
    rule = PreferenceRule()
    user = User("u1", preferences=["books"])
    item = Item("i1", tags=["books"])
    score = rule.score(user, item, Context())
    assert score > 0


def test_popularity_rule():
    rule = PopularityRule()
    item = Item("i1", tags=[], popularity_score=0.8)
    score = rule.score(None, item, None)
    assert score == 0.8


def test_freshness_rule_positive():
    rule = FreshnessRule()
    item = Item("i1", tags=[], created_at=time.time())
    score = rule.score(None, item, None)
    assert score >= 0


def test_diversity_rule_penalty():
    rule = DiversityRule()
    context = Context(
        recent_items=["old_item"],
        recent_tags=["tech"],
    )
    item = Item("i1", tags=["tech"])
    score = rule.score(None, item, context)
    assert score < 0


def test_business_rule():
    rule = BusinessRule()
    promoted = Item("p", tags=[], is_promoted=True)
    blocked = Item("b", tags=[], is_blocked=True)
    normal = Item("n", tags=[])

    assert rule.score(None, promoted, None) > 0
    assert rule.score(None, blocked, None) < 0
    assert rule.score(None, normal, None) == 0
    
