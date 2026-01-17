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
# config MODULE
# --------------------------------------------------
"""
Global configuration settings for the Rule-Based 
Recommendation Engine.
"""
# --------------------------------------------------
# imports
# --------------------------------------------------
import os


# -------------------------------
# General Settings
# -------------------------------
DEBUG = False
LOG_LEVEL = "INFO"
PROJECT_ROOT = os.path.abspath(
    os.path.join(os.path.dirname(__file__), "..")
)
LOG_FILE = os.path.join(PROJECT_ROOT, "logs", "engine.log")
DEFAULT_TOP_N = 10  # default number of recommendations

# Ensure log directory exists
os.makedirs(os.path.dirname(LOG_FILE), exist_ok=True)

# -------------------------------
# Rule Heights
# -------------------------------
# Each rule can have a weight (impact on final score)
RULE_WEIGHTS = {
    "preference": 1.5,
    "popularity": 1.0,
    "freshness": 1.2,
    "diversity": 1.0,
    "business": 0.8,
}

# Enable/ Disable specific rules
ENABLE_RULES = {
    "preference": True,
    "popularity": True,
    "freshness": True,
    "diversity": True,
    "business": True,
}


# -------------------------------
# Storage & Caching
# -------------------------------
CACHE_ENABLED = True
CACHE_BACKEND = "memory"    # or "disk"
DATA_DIR = os.path.join(PROJECT_ROOT, "data")
os.makedirs(DATA_DIR, exist_ok=True)
