@echo off
echo ====================================================================
echo  Manufacturing Quality Analysis - SQL Query Interface
echo ====================================================================
echo.
echo Database: quality_analysis.db
echo.
echo Type your SQL queries below (or 'exit' to quit)
echo Example: SELECT * FROM manufacturing_quality LIMIT 5;
echo. SQL> SELECT * FROM manufacturing_quality LIMIT 5;
SQL> SELECT product_name, AVG(quality_score) FROM manufacturing_quality GROUP BY product_name;
SQL> exit
echo ====================================================================
echo.

:query_loop
set /p query="SQL> "
if "%query%"=="exit" goto end
if "%query%"=="quit" goto end
if "%query%"=="" goto query_loop

sqlite3 quality_analysis.db "%query%"
echo.
goto query_loop

:end
echo.
echo Goodbye!
pause
