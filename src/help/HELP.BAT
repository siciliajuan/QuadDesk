@echo off
rem Compiles the QuadDesk help with HC31 (on the 486).
rem Usage: HELP [path of HC31.EXE], e.g. HELP C:\BCPP31\BIN\HC31
set HC=%1
if "%HC%"=="" set HC=HC31
%HC% QUADDESK.HPJ
if errorlevel 1 goto error
%HC% QDESK_ES.HPJ
if errorlevel 1 goto error
echo Done: QUADDESK.HLP and QDESK_ES.HLP
goto end
:error
echo *** Help compiler error: see QUADDESK.ERR or QDESK_ES.ERR ***
:end
