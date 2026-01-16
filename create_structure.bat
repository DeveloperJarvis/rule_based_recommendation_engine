@echo off

REM Root directory
@REM set ROOT=rule_based_recommendation_engine
set ROOT=.

REM Create directories if they do not exist
call :create_folder "%ROOT%"
call :create_folder "%ROOT%\config"
call :create_folder "%ROOT%\docs"
call :create_folder "%ROOT%\examples"
call :create_folder "%ROOT%\logs"
call :create_folder "%ROOT%\recommedation_engine"
call :create_folder "%ROOT%\tests"
call :create_folder "%ROOT%\recommedation_engine\core"
call :create_folder "%ROOT%\recommedation_engine\rules"
call :create_folder "%ROOT%\recommedation_engine\models"
call :create_folder "%ROOT%\recommedation_engine\explainability"
call :create_folder "%ROOT%\recommedation_engine\config"
call :create_folder "%ROOT%\recommedation_engine\utils"
call :create_folder "%ROOT%\recommedation_engine\exceptions"

REM Create files only if they do not exist
REM Python source files (with header)
call :create_py_file "%ROOT%\setup.py"
call :create_py_file "%ROOT%\main.py"

call :create_py_file "%ROOT%\config\__init__.py"
call :create_py_file "%ROOT%\config\config.py"

call :create_py_file "%ROOT%\examples\basic_recommendation.py"
call :create_py_file "%ROOT%\examples\custom_rules.py"
call :create_py_file "%ROOT%\examples\explainable_output.py"

call :create_py_file "%ROOT%\recommedation_engine\__init__.py"
call :create_py_file "%ROOT%\recommedation_engine\core\__init__.py"
call :create_py_file "%ROOT%\recommedation_engine\core\engine.py"
call :create_py_file "%ROOT%\recommedation_engine\core\scoring.py"
call :create_py_file "%ROOT%\recommedation_engine\core\ranking.py"
call :create_py_file "%ROOT%\recommedation_engine\core\pipeline.py"
call :create_py_file "%ROOT%\recommedation_engine\rules\__init__.py"
call :create_py_file "%ROOT%\recommedation_engine\rules\base.py"
call :create_py_file "%ROOT%\recommedation_engine\rules\preference.py"
call :create_py_file "%ROOT%\recommedation_engine\rules\popularity.py"
call :create_py_file "%ROOT%\recommedation_engine\rules\freshness.py"
call :create_py_file "%ROOT%\recommedation_engine\rules\diversity.py"
call :create_py_file "%ROOT%\recommedation_engine\rules\business.py"
call :create_py_file "%ROOT%\recommedation_engine\models\__init__.py"
call :create_py_file "%ROOT%\recommedation_engine\models\user.py"
call :create_py_file "%ROOT%\recommedation_engine\models\item.py"
call :create_py_file "%ROOT%\recommedation_engine\models\context.py"
call :create_py_file "%ROOT%\recommedation_engine\explainability\__init__.py"
call :create_py_file "%ROOT%\recommedation_engine\explainability\explanation.py"
call :create_py_file "%ROOT%\recommedation_engine\explainability\audit.py"
call :create_py_file "%ROOT%\recommedation_engine\config\__init__.py"
call :create_py_file "%ROOT%\recommedation_engine\config\defaults.py"
call :create_py_file "%ROOT%\recommedation_engine\config\rules_config.py"
call :create_py_file "%ROOT%\recommedation_engine\utils\__init__.py"
call :create_py_file "%ROOT%\recommedation_engine\utils\normalization.py"
call :create_py_file "%ROOT%\recommedation_engine\utils\validators.py"
call :create_py_file "%ROOT%\recommedation_engine\utils\logging.py"
call :create_py_file "%ROOT%\recommedation_engine\exceptions\__init__.py"
call :create_py_file "%ROOT%\recommedation_engine\exceptions\errors.py"

call :create_py_file "%ROOT%\tests\__init__.py"
call :create_py_file "%ROOT%\tests\test_engine.py"
call :create_py_file "%ROOT%\tests\test_rules.py"
call :create_py_file "%ROOT%\tests\test_scoring.py"
call :create_py_file "%ROOT%\tests\test_ranking.py"
call :create_py_file "%ROOT%\tests\test_explainability.py"

REM Non-Python files (empty)
call :create_file "%ROOT%\logs\engine.log"

call :create_file "%ROOT%\requirements.txt"
call :create_file "%ROOT%\README.md"
call :create_file "%ROOT%\LICENSE"

echo Folder structure created (existing files and folders were preserved).
goto :eof

REM -------------------------------------------
REM Create folders if does not exist
REM -------------------------------------------

:create_folder
if not exist "%~1" (
    mkdir "%~1"
)

REM -------------------------------------------
REM Create empty file if it does not exist
REM -------------------------------------------

:create_file
if not exist "%~1" (
    type nul > "%~1"
)

exit /b

REM -------------------------------------------
REM Create python file with GPL header
REM -------------------------------------------
:create_py_file
if exist "%~1" exit /b

set FILEPATH=%~1
set FILENAME=%~n1

(
echo # --------------------------------------------------
echo # -*- Python -*- Compatibility Header
echo #
echo # Copyright ^(C^) 2023 Developer Jarvis ^(Pen Name^)
echo #
echo # This file is part of the Rule-Based Recommendation Engine Library. This library is free
echo # software; you can redistribute it and/or modify it under the
echo # terms of the GNU General Public License as published by the
echo # Free Software Foundation; either version 3, or ^(at your option^)
echo # any later version.
echo #
echo # This program is distributed in the hope that it will be useful,
echo # but WITHOUT ANY WARRANTY; without even the implied warranty of
echo # MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
echo # GNU General Public License for more details.
echo #
echo # You should have received a copy of the GNU General Public License
echo # along with this program. If not, see ^<https://www.gnu.org/licenses/^>.
echo #
echo # SPDX-License-Identifier: GPL-3.0-or-later
echo #
echo # Rule-Based Recommendation Engine - Build a recommendation engine using heuristics and scoring rules
echo #                       Skills: algorithms, data structures, decision logic
echo #
echo # Author: Developer Jarvis ^(Pen Name^)
echo # Contact: https://github.com/DeveloperJarvis
echo #
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # %FILENAME%% MODULE
echo # --------------------------------------------------
echo.
echo # --------------------------------------------------
echo # imports
echo # --------------------------------------------------
echo.
) > "%FILEPATH%"

exit /b