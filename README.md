# QuadDesk - Virtual Desktops for Windows 3.1 and Windows 3.11

QuadDesk is a free, open-source virtual desktop manager for **Windows 3.1 and Windows 3.11**.

It brings modern multi-desktop functionality to 16 bit Windows, allowing you to organise your applications across four independent virtual desktops arranged in a convenient 2x2 layout.

> **Status:** v1.0 released. Tested on a real 486 with Windows 3.1.

## Features

* Four independent virtual desktops
* Live 2x2 desktop overview (pager)
* Quickly switch between desktops
* Keyboard shortcuts
* Native win16 application
* Fully tested on 640x480, 800x600 and 1024x768 resolutions. IT's design to fit any resolution
* Compatible with period-correct 1992 hardware and emulator


## What it does

QuadDesk gives you four desktops in a 2×2 grid:

```
1 2
3 4
```

Switch between them with **Ctrl+Alt+Shift+arrow keys**. Windows on hidden
desktops are parked off screen without changing their state, so maximized
windows stay maximized and every window still appears in the Task List.
Choosing a window of another desktop in the Task List (or with Alt+Tab) takes
you to its desktop.

The pager window shows the four desktops to scale, with the icon of every
window, the list of windows of the active desktop and the list of minimized
applications. Click a cell to go to that desktop. **Ctrl+Alt+Shift+Space**
shows or hides the pager; minimized, it becomes a live icon of the 2×2 grid.

To send a window to another desktop, drag it by its title bar onto that
desktop's cell in the pager, or use **Move to Desktop** in its system menu.

Minimized applications are visible on every desktop: restore one and it
opens on the desktop you are on. Program Manager is always at hand: open on
its own desktop and an icon on the others.

## Installation

Download the floppy image (`quaddesk-1.0.img`) or the zip from the
[releases](https://github.com/siciliajuan/quaddesk/releases), and run
`A:\SETUP` from Windows (File > Run). Setup installs to `C:\QUADDESK` (or
another directory), upgrades an existing installation keeping its
settings, adds QuadDesk to the Control Panel and creates a QuadDesk group
in Program Manager with QuadDesk, its help, the readme and the uninstaller.
English and Spanish are installed; QuadDesk follows the language of
Windows.

QuadDesk uses CTL3D.DLL for the 3D look when it is installed (it is not
included); without it, it has the plain Windows 3.1 look.

## Requirements

- Windows 3.1 or Windows for Workgroups 3.11 (tested in 386 enhanced mode)
- Designed for VGA (640×480); works at higher resolutions

## Building

QuadDesk is written in C for 16-bit Windows and builds with
[Open Watcom C 2.0](https://github.com/open-watcom/open-watcom-v2).

Linux or macOS:

```sh
export WATCOM=/path/to/open-watcom
./build.sh
```

DOS or Windows, with `%WATCOM%\BINW` in the `PATH`:

```bat
BUILD
```

The output goes to `build/`: `QUADDESK.EXE`, `QDHOOK.DLL`, `QDESK.CPL`,
`QDESKEN.DLL` and `QDESKES.DLL`, which must be kept in the same directory
(plus the test tools `QDQA.EXE` and `QDCPLT.EXE`).

The setup floppy also needs `SETUP.EXE` and `QDUNINST.EXE` (built too),
the help files compiled on a Windows 3.1 machine with HC31
(`src/help/HELP.BAT`; the compiled ones are kept in `src/help`), and
`docs/readme/README.TXT` and `LEAME.TXT` in Windows ANSI.

## Project layout

```
src/        C sources
docs/       design specification (DESIGN.md) and decision log (DECISIONS.md)
tests/      manual test guides for each milestone, the full QA plan (QA.TXT)
            and the QDQA.EXE QA tool (tests/qdqa)
tools/      mklang.py: generates the language resources from docs/TEXTS.md
build.sh    build script for Linux and macOS
BUILD.BAT   build script for DOS and Windows
```

## Design

The full specification lives in [docs/DESIGN.md](docs/DESIGN.md) and every
decision, with its reasons, in [docs/DECISIONS.md](docs/DECISIONS.md).

## Known limitations

- The shortcuts do not work while a DOS session is running full screen
  (the keyboard belongs to the DOS virtual machine).
- Cascade, Tile and Arrange Icons in the Task List bring the windows of every
  desktop to the current one.

## License

MIT. See [LICENSE](LICENSE).
