QuadDesk 1.1 - Virtual desktops for Windows 3.1
===============================================

QuadDesk gives Windows 3.1 four virtual desktops, arranged in a 2x2 grid.
Each desktop keeps its own windows; you switch between them with the
keyboard or with the pager, a small window that shows all four desktops
to scale.

Copyright (c) 2026 Juan Sicilia. Released under the MIT License.
https://github.com/siciliajuan/quaddesk


CONTENTS
--------
  1. Requirements
  2. Installing
  3. Getting started
  4. Moving windows to another desktop
  5. Minimizing QuadDesk
  6. Preferences
  7. Known issues
  8. Uninstalling
  9. Files


1. REQUIREMENTS
---------------
  - Windows 3.1 or Windows for Workgroups 3.11, in any mode (tested in
    386 enhanced mode).
  - Designed for VGA (640x480); works at higher resolutions.
  - About 100 KB of disk space.


2. INSTALLING
-------------
  1. Insert the QuadDesk floppy disk.
  2. In Program Manager, choose File > Run and type A:\SETUP
     (or double-click SETUP.EXE in File Manager).
  3. Accept or change the directory (C:\QUADDESK by default).

  Setup copies the files, creates the QuadDesk group in Program Manager
  and adds QuadDesk to the Control Panel. If an older version is
  installed, Setup upgrades it and keeps your settings. If QuadDesk or the
  Control Panel is open, Setup asks you to close it first.


3. GETTING STARTED
------------------
  Start QuadDesk from its group in Program Manager. The pager appears in
  the top right corner of the screen:

  - The four cells are the four desktops; the active one is highlighted.
    Click a cell to go to that desktop.
  - Below the cells, the list shows the windows of the active desktop, or
    of the desktop under the mouse pointer. Double-click a window to go
    to it.
  - The second list shows the minimized applications. They are visible on
    every desktop: restoring one opens it on the current desktop.

  Keyboard shortcuts (they can be changed in Preferences):

    Ctrl+Alt+Shift+Up, Down, Left, Right   Go to the desktop in that
                                           direction.
    Ctrl+Alt+Shift+Space                   Show or hide QuadDesk.

  When you leave a desktop, its windows are moved off the screen; when
  you come back, they return to the same place, and the window that had
  the focus gets it back.

  If an application on another desktop shows a message, it stays on that
  desktop and its cell blinks until you go there.

  Choosing a window of another desktop in the Task List (Ctrl+Esc) or
  with Alt+Tab takes you to its desktop.

  Opening QuadDesk while it is already running shows the running one.


4. MOVING WINDOWS TO ANOTHER DESKTOP
------------------------------------
  - Drag the window by its title bar and drop it on a cell of the pager.
    The window goes to that desktop, in the same position, and you stay
    where you are.
  - Or use "Move to Desktop" in the window's system menu (Alt+Space, D,
    and the desktop number).

  Dialog boxes and minimized windows cannot be moved: they go with their
  application.


5. MINIMIZING QUADDESK
----------------------
  When minimized, QuadDesk shows a live icon: a small 2x2 grid with the
  active desktop in blue. A desktop with a pending message blinks.

  If you turn off "Show icon" in Preferences, minimizing hides QuadDesk
  completely. It can then only be shown with the show/hide shortcut, and
  its preferences are only available in the Control Panel.


6. PREFERENCES
--------------
  Open them with Options > Preferences in the pager, from its system menu,
  or with the QuadDesk icon in the Control Panel. You can change:

  - The five shortcuts. Each one needs at least one of Ctrl or Alt, they
    must all be different, and the ones reserved by Windows are refused.
  - Show icon: the live icon when minimized (see section 5).
  - Start QuadDesk with Windows.

  Changes apply when you press OK. Settings are kept in QUADDESK.INI, in
  the Windows directory.

  QuadDesk is in English or in Spanish, following the language set in
  the Control Panel (International).


7. KNOWN ISSUES
---------------
  - The shortcuts do not work while an MS-DOS program runs full screen.
    Switch back to Windows first (Alt+Enter or Alt+Tab).

  - Cascade, Tile and Arrange Icons in the Task List arrange every
    window, including those of other desktops: they all come to the
    current desktop. This is also a quick way to gather all your windows.

  - If QuadDesk stops unexpectedly, windows of other desktops stay off
    the screen. To bring them back:
      - start QuadDesk again: it brings back any window left off screen;
      - or open the Task List (Ctrl+Esc) and choose Cascade or Tile.
    When QuadDesk exits normally, or Windows shuts down, every window is
    brought back automatically.

  - A program that minimizes or maximizes itself while it is on another
    desktop can open off the screen when you restore it. Start QuadDesk
    again, or choose Cascade in the Task List, to bring it back.


8. UNINSTALLING
---------------
  Open "Uninstall QuadDesk" in the QuadDesk group. It closes QuadDesk
  (bringing all windows back), and removes its files, its group, its
  Control Panel entry, its line in WIN.INI and QUADDESK.INI.


9. FILES
--------
  QUADDESK.EXE   The program
  QDHOOK.DLL     Keyboard, mouse and window hooks
  QDESK.CPL      Control Panel applet
  QDESKEN.DLL    English texts
  QDESKES.DLL    Spanish texts
  QUADDESK.HLP   Help (English)
  QDESK_ES.HLP   Help (Spanish)
  QDUNINST.EXE   Uninstaller
  README.TXT     This file
  LEAME.TXT      This file in Spanish
  QUADDESK.INI   Settings (in the Windows directory)
