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
# test_explainability MODULE
# --------------------------------------------------

# --------------------------------------------------
# imports
# --------------------------------------------------
from recommedation_engine.explainability.explanation import Explanation
from recommedation_engine.explainability.audit import AuditLog


def test_explanation_accumulates_score():
    explanation = Explanation()
    explanation.add("rule1", 2.0, 1.5)
    explanation.add("rule2", 1.0, 2.0)

    data = explanation.to_dict()

    assert "total_score" in data
    assert len(data["details"]) == 2
    assert data["total_score"] == (2.0 * 1.5 + 1.0 * 2.0)


def test_audit_log_records_entries():
    audit = AuditLog()
    audit.record(
        user_id="u1",
        item_id="i1",
        explanation={"example": "data"}
    )

    records = audit.export()
    assert len(records) == 1
    assert records[0]["user_id"] == "u1"
