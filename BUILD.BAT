@echo off
rem Build QuadDesk with Open Watcom C 2.0 (DOS or Windows).
rem Requires the WATCOM environment variable and %WATCOM%\BINW in the PATH.

if "%WATCOM%"=="" goto nowatcom
set INCLUDE=%WATCOM%\H;%WATCOM%\H\WIN
if not exist BUILD\NUL md BUILD
cd BUILD

echo Building QDHOOK.DLL
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -bd -zu -fo=qdhook.obj ..\SRC\QDHOOK.C
if errorlevel 1 goto error
wlink op q system windows_dll file qdhook.obj name qdhook.dll
if errorlevel 1 goto error
wlib -q -n qdhook.lib +qdhook.dll
if errorlevel 1 goto error

echo Building QUADDESK.EXE
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -fo=quaddesk.obj ..\SRC\QUADDESK.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -fo=pager.obj ..\SRC\PAGER.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -fo=settings.obj ..\SRC\SETTINGS.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -fo=prefs.obj ..\SRC\PREFS.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -fo=ctl3d.obj ..\SRC\CTL3D.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -fo=lang.obj ..\SRC\LANG.C
if errorlevel 1 goto error
wrc -q -r -bt=windows -i=..\SRC -fo=quaddesk.res ..\SRC\QUADDESK.RC
if errorlevel 1 goto error
wlink op q system windows file quaddesk.obj file pager.obj file settings.obj file prefs.obj file ctl3d.obj file lang.obj library qdhook.lib name quaddesk.exe option stack=8k option heapsize=4k option resource=quaddesk.res
if errorlevel 1 goto error

echo Building QDESK.CPL
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -bd -zu -fo=cpl.obj ..\SRC\CPL.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -bd -zu -fo=settingsd.obj ..\SRC\SETTINGS.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -bd -zu -fo=prefsd.obj ..\SRC\PREFS.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -bd -zu -fo=ctl3dd.obj ..\SRC\CTL3D.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -bd -zu -fo=langd.obj ..\SRC\LANG.C
if errorlevel 1 goto error
wrc -q -r -bt=windows -i=..\SRC -fo=cpl.res ..\SRC\CPL.RC
if errorlevel 1 goto error
wlink op q system windows_dll file cpl.obj file settingsd.obj file prefsd.obj file ctl3dd.obj file langd.obj name qdesk.cpl option resource=cpl.res option description 'CPL:QuadDesk' option modname=QDESK
if errorlevel 1 goto error

echo Building QDQA.EXE (QA tool, not part of QuadDesk)
wcc -q -bt=windows -ml -zw -ox -w4 -fo=qdqa.obj ..\TESTS\QDQA\QDQA.C
if errorlevel 1 goto error
wlink op q system windows file qdqa.obj name qdqa.exe option stack=8k option heapsize=4k
if errorlevel 1 goto error

echo Building QDESKEN.DLL and QDESKES.DLL (texts)
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -bd -zu -fo=langdll.obj ..\SRC\LANGDLL.C
if errorlevel 1 goto error
wrc -q -r -bt=windows -i=..\SRC -fo=qdesken.res ..\SRC\QDESKEN.RC
if errorlevel 1 goto error
wlink op q system windows_dll file langdll.obj name qdesken.dll option resource=qdesken.res option modname=QDESKEN
if errorlevel 1 goto error
wrc -q -r -bt=windows -i=..\SRC -fo=qdeskes.res ..\SRC\QDESKES.RC
if errorlevel 1 goto error
wlink op q system windows_dll file langdll.obj name qdeskes.dll option resource=qdeskes.res option modname=QDESKES
if errorlevel 1 goto error

echo Building SETUP.EXE and QDUNINST.EXE
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -i=..\SRC\SETUP -fo=setup.obj ..\SRC\SETUP\SETUP.C
if errorlevel 1 goto error
wcc -q -bt=windows -ml -zw -ox -w4 -i=..\SRC -i=..\SRC\SETUP -DUNINSTALL -fo=uninst.obj ..\SRC\SETUP\SETUP.C
if errorlevel 1 goto error
wrc -q -r -bt=windows -i=..\SRC\SETUP -i=..\SRC -fo=setup.res ..\SRC\SETUP\SETUP.RC
if errorlevel 1 goto error
wrc -q -r -bt=windows -i=..\SRC\SETUP -i=..\SRC -dUNINSTALL -fo=uninst.res ..\SRC\SETUP\SETUP.RC
if errorlevel 1 goto error
wlink op q system windows name setup.exe option modname=QDSETUP option stack=8k option heapsize=4k file setup.obj library ddeml option resource=setup.res
if errorlevel 1 goto error
wlink op q system windows name qduninst.exe option modname=QDUNINST option stack=8k option heapsize=4k file uninst.obj library ddeml option resource=uninst.res
if errorlevel 1 goto error

echo Building QDCPLT.EXE (CPL test tool, not part of QuadDesk)
wcc -q -bt=windows -ml -zw -ox -w4 -fo=cpltest.obj ..\TESTS\CPLTEST\CPLTEST.C
if errorlevel 1 goto error
wlink op q system windows file cpltest.obj name qdcplt.exe option stack=8k option heapsize=4k
if errorlevel 1 goto error

cd ..
echo Done: QUADDESK.EXE, QDHOOK.DLL, QDESK.CPL, QDESKEN.DLL, QDESKES.DLL, SETUP.EXE, QDUNINST.EXE, QDQA.EXE and QDCPLT.EXE in BUILD
goto end

:nowatcom
echo Set the WATCOM environment variable first.
goto end

:error
cd ..
echo *** Build failed ***

:end
