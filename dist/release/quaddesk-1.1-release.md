# QuadDesk 1.1

Four virtual desktops for **Windows 3.1**, in a 2×2 grid. This release makes the focus behave: minimizing a window never takes you to another desktop. Tested on a real 486.

## Install

Write `quaddesk-1.1.img` to a 3.5" 1.44 MB floppy (or unzip `quaddesk-1.1.zip` to a floppy or a directory) and run `A:\SETUP` from Windows (File > Run). Setup upgrades an existing installation and keeps its settings.

## What's new since v1.0

- **Minimizing never changes desktop.** Windows 3.1 gives the focus to the previously active window when you minimize one, and that window could be on another desktop, so QuadDesk jumped there. Now you stay where you are: the focus goes to the window you used before on this desktop, if it is still open (the pager too), or else to the icon you just minimized.
- **Move to Desktop** gives the focus to the window you used before on this desktop.
- **Coming back to a desktop** where you left an icon with the focus: the icon keeps it only if no window is open there; otherwise the last window you used there gets it.

See [CHANGELOG.md](CHANGELOG.md) for the full history.

## Requirements

Windows 3.1 or Windows for Workgroups 3.11 (tested in 386 enhanced mode). Designed for VGA (640×480).

## Known issues

- An application that minimizes or maximizes itself while it is on another desktop can open off screen when restored. Restarting QuadDesk, or Cascade in the Task List, brings it back.
- A few corner cases with Program Manager when switching desktops, and Cascade/Tile with Program Manager on another desktop.

All of them are listed in [docs/DESIGN.md](docs/DESIGN.md), section 13.

---

MIT License · © 2026 Juan Sicilia
