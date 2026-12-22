# QuadDesk — Design specification (v1)

This document is the **single source of truth** for QuadDesk v1. If code,
mockups or anything said elsewhere contradicts it, this document wins. To
change a decision, update this file (and log it in
[DECISIONS.md](DECISIONS.md)) before changing the code.

Status legend: **[decided]** agreed and final for v1 · **[validated]** also
proven on real hardware · **[proposed]** suggested, waiting for approval ·
**[open]** not decided yet.

---

## 1. Product

- **Name:** QuadDesk (shown on screen exactly like that). File names use
  `QUADDESK`. Renamed from "VDESK" because an open-source *VDesk* for
  Windows 10 already exists. [decided]
- **Platform:** Windows 3.1 and Windows for Workgroups 3.11. No specific
  operating mode is required (the hooks also work in standard mode); tested
  in 386 enhanced mode. [decided]
- **Screen:** designed around 640×480 (VGA) and must work well at higher
  resolutions. Never describe it as "only for 640×480". [decided]
- **License:** MIT. [decided]
- **Audience:** retro computing enthusiasts; the look and behaviour must feel
  native to Windows 3.1. [decided]

## 2. Desktops

- Four desktops in a **fixed 2×2 grid**, numbered, with no names and no
  link to Program Manager groups. [decided]

  ```
  1 2
  3 4
  ```

- **Hiding technique:** windows of hidden desktops are moved off screen with
  `SetWindowPos(... SWP_NOSIZE | SWP_NOZORDER | SWP_NOACTIVATE)` to the
  right; they are never hidden with `SW_HIDE`. Their state does not
  change: maximized windows stay maximized, minimized ones stay icons.
  [validated: maximized windows, on the 486 and in the emulator]
- **Any resolution:** the parking distance is twice the screen width
  (`SM_CXSCREEN`), at least 2000 px. A window counts as off screen when its
  left edge is beyond the right edge of the screen; any window that can be
  seen, even one that only peeks in from the right, is on screen. No fixed
  pixel threshold is used. [decided]
- Windows that stay visible on every desktop (never moved): QuadDesk itself
  (the pager follows the user from desktop to desktop when open) and
  system-modal windows, **and every window they own**, such as the label
  under QuadDesk's minimized icon (a separate window in Windows 3.1).
  [decided]
- **Program Manager** must always be at hand, so it has its own rules
  (D-054 to D-059; they supersede D-051 and D-052). It is the only window
  whose state QuadDesk changes:
  - **Minimized by the user:** its icon is shown on every desktop, and
    QuadDesk never restores it by itself, not even on the desktop where
    the user minimized it. [decided — D-055]
  - **Open (normal or maximized):** it belongs to the desktop where it is
    open. When the user leaves that desktop, QuadDesk minimizes it, so on
    every other desktop it appears as an icon. [decided — D-054]
  - **Back to its desktop without touching the icon:** QuadDesk restores it
    there automatically, normal or maximized as it was, and at the same
    depth among that desktop's windows (a window that covered it still
    covers it). [decided — D-056, D-103]
  - **Restoring the icon on another desktop** (double click, Restore in its
    menu, or Switch To in the Task List) opens it on that desktop in the
    state it had, and it now belongs to that desktop. Because its icon is
    on every desktop, choosing it in the Task List or with Alt+Tab never
    makes QuadDesk jump. [decided — D-054, D-057]
  - **Exit and shutdown:** if QuadDesk minimized it, it is restored first,
    because Program Manager saves its state on exit and would otherwise
    start minimized next time. If the shutdown is cancelled, it is
    minimized again. [decided — D-058]
- **Popup menus** (class `#32768`) are never managed: never parked, never
  counted as a window of a desktop, never shown in the pager and never
  chosen to receive the focus. [decided — D-091]
- Windows marked "always on top" by their application stay on their own
  desktop like any other window. [decided]
- **Minimized applications are visible on every desktop**: their icons
  are never parked. Restoring one on any desktop (double click, Task List,
  opening it again from Program Manager) opens it on that desktop, which
  it then belongs to. [decided — D-096, D-112; supersedes D-074 and D-073]
- **Focus:** if a dialog appeared on a desktop while the user was away, it
  gets the focus (and comes to the front) when the user arrives there, so
  it is the first thing they see; this takes precedence over the rule
  below. [decided — D-060]
- QuadDesk remembers which window had the focus on each desktop
  and gives it back when the user returns. If that window no longer exists
  (or the desktop was never visited), the topmost window of the desktop is
  activated; if there is none, Program Manager (open on that desktop or as
  its icon, which is on every desktop), and QuadDesk itself as a last
  resort, so keyboard input never goes to an off-screen window.
  [decided — D-036, D-059]

## 3. Keyboard

- **Switch desktop:** Ctrl+Alt+Shift+arrow keys to go up, down, left or
  right. No wrap-around: if there is no desktop in that direction, nothing
  happens. Works whether QuadDesk is open, minimized or hidden.
  (Ctrl+Alt+arrows was rejected because it clashes with the author's window
  manager.) [decided]
- **Show/hide QuadDesk:** Ctrl+Alt+Shift+Space. [decided]
  - minimized or hidden → restored and brought to the front
  - open but not active → brought to the front
  - open and active → minimized (or hidden if "Show icon" is off)
- All five shortcuts are configurable in Preferences. [decided]
- Known limitation: shortcuts do not work while a DOS session runs full
  screen. [decided — documented]

## 4. Pager window

- **Fixed size** at any resolution: each desktop cell is **96×72 px** (4:3,
  80×60 until D-138) and represents the whole screen to scale. [decided]
- **Menu bar:** `Options` → `Preferences...`; `Help` → `Contents`,
  `Search for Help On...`, `How to Use Help`, separator,
  `About QuadDesk...`. F1 opens the help. [decided]
- **System menu** of the pager (and of its icon) adds, after a separator,
  `Preferences...` and `About QuadDesk...`. [decided]
- **Look (D-151):** the pager looks like the dialogs and follows the colour
  scheme everywhere, chosen only by whether CTL3D.DLL is loaded. Without
  CTL3D: window-colour background (white) and flat black frames. With
  CTL3D: button-face background (grey), cells with a bevel and an inner
  black line (D-154) and lists made 3D by CTL3D itself. Texts in
  the system colours; list rows in the window colour. [decided]
- **Cells:** label `Desktop N` plus the scaled thumbnail. Labels are like
  title bars: the active desktop's label in the active title bar colours
  while the pager is active and in the inactive ones otherwise (D-100),
  always with its name in **bold**; the other labels in the inactive title
  bar colours with the name in normal weight. Without CTL3D the active cell
  has a double black frame and a 2 px line under its label; with CTL3D
  each cell has the 1 px outer bevel and, inside it, a black 1 px line all
  round, and the label sits inside the bevel, the whole width of the cell,
  its frame on that line, so cell and label are one piece; the cells are
  otherwise alike, so the label tells the active one apart. Clicking a cell
  switches to it. [decided — D-151, D-154]
- **Lists:** the same 7 px before each list header (from the cells and
  from the first list), 7 px from a header to its list and 2 px of white
  at the top inside each list. [decided — D-151]
- **Window thumbnails** inside each cell: the application icon at 32×32 if it
  fits, otherwise an empty rectangle. 16×16 icons are not drawn in the
  thumbnails: tested on the 486, they are not legible. Thumbnails cannot be
  dragged. [validated — D-072]
- **Icons in the window list** are 16×16, shrunk from the 32×32 icon by
  keeping, for each 2×2 block, the colour that appears most (the darkest on
  a tie), so outlines survive. If they are still not legible on the 486,
  the list becomes text only. [decided — D-072]
- Each thumbnail is a rectangle in the window colour with a frame and a
  strip that imitates the title bar: dark grey for the topmost window of
  the desktop, window colour (white) for the others (D-151); **maximized** windows are drawn without that
  strip, because under the cell label it looked like a shadow (D-081), and
  without the frame, because their border is off the screen and on the
  cell's border it looked like the active cell's frame (D-156). [decided]
- Minimized windows are **not drawn** as thumbnails (they are icons, not
  windows); they still appear in the window list. [decided — D-068]
- Exception: Program Manager minimized **by QuadDesk** on leaving its
  desktop is still drawn as a window in that desktop's cell, at the size
  and position it will have when restored (full cell if maximized), because
  for the user it is still open there. [decided — D-076] It keeps the depth
  it had among that desktop's windows when it was minimized, even if its
  icon later moves in the Z order. [decided — D-093]
- **About QuadDesk...** is, for now, a standard message box with the name,
  version, copyright and MIT license. **To be reviewed later** (a custom
  dialog with the icon is an option). [decided for now — D-069, review
  pending]
- **Two lists** below the grid (the pager is about 442 px high and still
  fits 640×480) [decided — D-097, D-112]:
- **Window list** (5 rows), `Windows on desktop N (X):`:
  - shows the open windows of the active desktop; while the mouse is over another
    cell, it shows that desktop's windows instead and goes back to the
    active desktop when the mouse leaves the grid (in the gaps between
    cells the last cell's list is kept, so it does not flash); [decided —
    D-071]
  - fixed height for **5 items**, with a vertical scrollbar if there are
    more; to scroll the list of another desktop the user has to switch to
    it first; [decided]
  - the header shows a counter: `Windows on desktop N (X):`; [decided]
  - Program Manager is in it when it is open on the listed desktop (also
    while QuadDesk keeps it minimized there, D-076). [decided — D-097]
- **Minimized list** (3 rows), `Minimized applications (Y):`: every
  minimized application, the same on every desktop. Program Manager is
  always its first row on every desktop where it is not open (also while
  it is open on its own). Hovering over the cells never repaints it; it
  only changes when an application is minimized or restored. [decided —
  D-097, D-099, D-104]
- Both lists [decided]:
  - **double click** on a window works like Switch To in the Task List:
    the window gets the focus (or its active dialog, if it has one), and a
    minimized window is restored first. Program Manager as an icon is
    restored on the current desktop and now belongs to it (as in D-057).
    A single click does nothing and no row is shown as selected. In the
    window list it only applies to the active desktop's windows, because
    the list goes back to the active desktop when the mouse leaves the
    cells; in the minimized list it restores the application on the
    current desktop. [decided — D-077, D-096]
- **No status bar** (D-138): its space went to bigger cells, so the Spanish
  texts fit. Until then it showed the navigation shortcut hint.
  [decided]
- The pager is **not always on top**; it can be covered by other windows.
  [decided]
- **The pager while navigating** — switching with Ctrl+Alt+Shift+arrows
  or by clicking a cell [decided — D-095, D-101, D-112]:
  - if the pager is open and **active**, it stays active and in front on
    the new desktop; a pending dialog there does not take the focus;
  - if it is open and **inactive**, it stays inactive: the focus goes to
    the desktop's remembered window (or Program Manager's icon on an
    empty desktop) and the pager goes back to the depth it had among
    that desktop's windows;
  - switches from the Task List, Alt+Tab or the list double click are
    unchanged (the chosen window gets the focus);
  - only the two cells whose highlight changes are repainted.
- **Refresh:** WH_CBT events (create, destroy, minimize, maximize) plus a
  100 ms timer for moves and resizes that only repaints when something
  changed. This single 100 ms timer also checks for new dialogs (milestone 1
  uses a temporary 500 ms timer). The grid and the list are tracked
  separately: hovering over the cells only repaints the list and its
  header, never the cells. [decided — D-075] The blinking of pending
  dialogs only repaints the blinking cells. [decided — D-092]

## 5. Moving windows between desktops

- **Drag and drop:** the user drags a real window by its title bar and drops
  it on a pager cell. [decided]
  - Dropped on another desktop's cell: the window goes back to the position
    it had before the drag and is sent to that desktop. [validated]
  - Dropped on the current desktop's cell: it goes back to its previous
    position (no change). [decided]
  - Dropped outside the pager: normal Windows move. [validated]
  - No highlight is possible during the drag (the Windows 3.1 move loop is
    modal). No extra blink either: the confirmation is seeing the window
    appear in the destination thumbnail. [validated / decided]
  - Implementation notes: start detected with WH_CBT `HCBT_MOVESIZE`; the end
    must not rely only on the mouse hook seeing the button-up (the move loop
    can swallow it). Clicking a title bar without moving starts a move loop
    too: the "moving" state must end as soon as the button is up. [validated]
  - Only onto the open pager; the live icon is not a drop target.
    [decided — D-114]
  - Only mouse drags count: moving a window with the keyboard (Alt+Space,
    Move) is a normal move. A drag that changes the window's size was a
    resize and is ignored. [decided]
- **Extended system menu** of every window: `Move to Desktop ▸` with
  `Desktop 1`…`Desktop 4` (the current one checked and greyed). Keyboard path:
  Alt+Space, then the mnemonic, then the number. [decided]
- **After moving a window** to another desktop, the user stays on the
  current desktop: the window disappears from the screen and appears in
  the destination thumbnail; the focus goes to the next window of the
  current desktop. When the user goes to the destination desktop, the
  moved window gets the focus. [decided — D-115]
- **Dialogs and other owned windows cannot be moved** (they always go with
  their application, D-020): dropped on a cell they go back to their place
  and nothing else happens; in their system menu `Move to Desktop` is
  greyed. [decided — D-116]
- **Program Manager can be moved**: the destination becomes its desktop
  (open there, an icon on the others), as when it is restored on another
  desktop (D-054). [decided — D-117]
- **Minimized windows** are on every desktop (D-096), so moving them has no
  effect: `Move to Desktop` is greyed and dropping an icon on a cell does
  nothing. [decided — D-118]
- "Visible on all desktops" is **not** in v1 (see section 13). [decided]

## 6. Windows from other desktops

- **Task List / Alt+Tab:** activating a window that lives on another desktop
  switches to that desktop, and that window gets the focus (not the one
  that was active when the user left that desktop). [decided — D-061]
- **Dialogs and message boxes** opened by an application on another desktop
  stay with their application (including `MessageBox`, which QuadDesk moves
  to the owner's desktop). That desktop's cell blinks in the pager and in the
  live icon until the user goes there. No extra beep. [decided]
- A dialog that has just been created on a hidden desktop does **not**
  trigger a desktop switch, even though Windows activates it when it opens
  (otherwise the rule above would make QuadDesk jump every time a background
  application shows a message). Activating a window that already existed,
  for example with Alt+Tab, does switch. This includes **End Task** in the
  Task List: Windows activates the application before closing it, so
  QuadDesk goes to its desktop, where the user sees its "save changes?"
  question. This is accepted as correct behaviour (D-048). This is the technical consequence
  of the previous rule (D-020). Implemented as: the activation of a window
  QuadDesk found less than 1.5 s ago never causes a jump. [decided — D-039,
  D-070]
- **System-modal** message boxes and system errors (GPF, drive not ready…)
  always appear on the current desktop. [decided] When one is closed, the
  user stays on the current desktop even if Windows gives the focus back
  to its owner on another desktop. [decided — D-107]
- **Dialogs without owner** (class `#32770`, for example a `MessageBox`
  called with no owner window) belong to the application (task) that
  created them: if that application has no window on the current desktop
  but has windows on another one, the dialog goes there. If its windows are
  spread over several other desktops, it goes to the desktop of the first
  one QuadDesk finds. [decided]
- **Other new windows without owner** go to the current desktop (for
  example a second main window). A window created hidden is assigned when
  it is shown. [decided]
- **Cascade, Tile and Arrange Icons** (Task List) bring every window on
  screen: QuadDesk moves those windows to the current desktop. This doubles
  as an emergency recovery and is documented in the help and the README.
  Icons are never parked (D-096), so restoring a minimized application
  always opens it on the current desktop (D-073 superseded).
  Minimized windows are not touched by Cascade or Tile; this includes
  Program Manager while it is an icon on other desktops (D-054), which
  stays as it is. [decided — D-062]

## 7. Minimizing and the live icon

- When minimized, QuadDesk shows a **live icon**: a 2×2 grid with the active
  desktop in navy (fixed colours, like every Windows 3.1 icon; it does not
  follow the colour scheme — D-079). A desktop with a pending dialog blinks (inverted colours,
  every 500 ms). The icon label is just `QuadDesk`, with no desktop number.
  [decided]
- Option **Show icon** (Preferences, "When minimized"): when off, minimizing
  hides QuadDesk completely (no icon; it also disappears from the Task List).
  It can only be shown again with the show/hide shortcut, and while hidden
  the preferences are only reachable from the Control Panel. [decided]
- Unchecking it shows a warning with **OK** and **Cancel** (Cancel re-checks
  the box):
  > Without an icon, QuadDesk can only be shown with the shortcut
  > *[configured shortcut]*.
  > While it is hidden, the preferences are only available in the Control
  > Panel. [decided]

## 8. Preferences

- Opened from `Options ▸ Preferences...`, from the system menu of the pager or
  its icon, and from `QDESK.CPL` in the Control Panel. [decided]
- Native Windows 3.1 dialog (CTL3D look when available). Buttons: `OK`
  (default), `Cancel`, `Help`; `Help` is added with the help files in v0.6,
  until then it is not shown (D-130). Must fit in 640×480. [decided]
- A shortcut works only with exactly its modifiers: with Ctrl+Alt+Up,
  Ctrl+Alt+Shift+Up reaches the active application (D-131). [decided]
- Unchecking "Show icon" while QuadDesk is minimized hides the icon as
  soon as OK is pressed (D-131). [decided]
- The pager has no status bar any more (D-138; D-129 and D-136 no longer
  apply). [decided]
- Groups: [decided]
  1. **Shortcuts:** Up, Down, Left, Right, Show/hide QuadDesk. Each row has
     `Ctrl`, `Alt`, `Shift` checkboxes and a key drop-down list (Windows 3.1
     has no hotkey control).
  2. **When minimized:** `Show icon` (checked by default).
  3. **Start-up:** `Start QuadDesk with Windows` (unchecked by default).
- No sound option: switching desktops is silent (D-122). [decided]
- Key drop-down list: arrow keys, Space, A–Z, 0–9, F1–F12, Home, End,
  Page Up, Page Down, Insert, Delete. Defaults: Ctrl+Alt+Shift+arrows and
  Ctrl+Alt+Shift+Space (D-123). [decided]
- Changes apply when OK is pressed: new shortcuts work at once, without
  restarting QuadDesk (D-124). [decided]
- Settings are kept in `QUADDESK.INI` in the Windows directory (D-121).
  [decided]
- `QDESK.CPL` has its own copy of the dialog (the same source compiled
  into both). It writes QUADDESK.INI and, if QuadDesk is running, tells it
  to reload the settings; if QuadDesk is not running, the settings are only
  saved and apply the next time it starts (D-125). [decided]
- Validation on OK: no duplicated shortcuts; none of the combinations reserved
  by Windows (Ctrl+Alt+Del, Alt+Tab, Alt+Esc, Ctrl+Esc, Alt+Space); every
  shortcut includes Ctrl or Alt. On error: message box and the dialog stays
  open with focus on the offending row. [decided]
- Start with Windows: QuadDesk adds or removes itself in the `load=` line of
  WIN.INI (Windows starts it minimized). [decided]
- Not configurable in v1: grid size, desktop names, hide-vs-move technique
  (always move), gathering windows on exit (always). [decided]

## 9. Exit and recovery

- On exit, and as soon as Windows starts shutting down
  (`WM_QUERYENDSESSION`, before any application receives `WM_ENDSESSION`),
  every window comes back on screen, so no application saves an off-screen
  position. If an application cancels the shutdown, the windows go back to
  their desktops. There is
  no manual "Gather all windows" command (too easy to trigger by mistake).
  [decided]
- At start-up, windows left off screen by a previous crash are brought back
  by the same parking distance; if that would still leave them out of
  sight, they go to the left edge of the screen. [decided]

## 10. Languages

- English and Spanish. One `QUADDESK.EXE` plus one resource DLL per language:
  `QDESKEN.DLL`, `QDESKES.DLL`. [decided]
- Language detected automatically from `sLanguage` in the `[intl]` section of
  WIN.INI (`esp`/`esn` → Spanish); English otherwise. No language option in
  Preferences. Setup installs both. [decided]
- Every text goes in the language DLLs: menus, messages, dialogs, the
  "Move to Desktop ▸ / Desktop N" entries of the system menu, the cell
  labels and the About box. `QDESK.CPL` uses the same DLLs (D-126).
  [decided]
- If the DLL of the detected language is missing, the English one is used;
  if both are missing, a fixed English message is shown and QuadDesk does
  not start (D-127). [decided]
- The Spanish texts are proposed by Claude as a table, reviewed by Juan,
  then added (D-127). [decided]
- The approved texts are in `docs/TEXTS.md`; `tools/mklang.py` generates
  `src/qdesken.rc` and `src/qdeskes.rc` from them (Windows ANSI). The DLLs
  are loaded by full path from the directory of QUADDESK.EXE or QDESK.CPL.
  QDESK.CPL keeps its Control Panel name and description in both
  languages, because Control Panel reads them from the CPL itself (D-137).
  [decided]

## 11. Files

| File | Purpose |
|---|---|
| `QUADDESK.EXE` | Main program |
| `QDHOOK.DLL` | System hooks (keyboard, CBT, mouse) |
| `QDESK.CPL` | Control Panel applet (not QUADDESK.CPL: D-134) |
| `QDESKEN.DLL` / `QDESKES.DLL` | English / Spanish texts and the Preferences dialog |
| `QUADDESK.HLP` / `QDESK_ES.HLP` | English / Spanish help |
| `QUADDESK.INI` | Settings |
| `QDUNINST.EXE` | Uninstaller |
| `README.TXT` / `LEAME.TXT` | English / Spanish readme |

[decided]

## 12. Installation, help and documentation

- **Setup:** own SETUP program, in the same style as the author's
  win31-calc-unified project, on floppy. [decided]
- `QDESK.CPL` is registered in the `[MMCPL]` section of CONTROL.INI
  (nothing is copied to the SYSTEM directory). [decided]
- Program Manager group **QuadDesk** with the program, help, readme and
  uninstaller. No icon in the StartUp group. [decided]
- **Setup implementation** (D-143, D-148): `src/setup/setup.c`, built twice
  (SETUP.EXE, module QDSETUP; QDUNINST.EXE, module QDUNINST), texts from
  `tools/mksetup.py`. Installation record in QUADDESK.INI `[Setup]`
  (`Dir`, `Version`). The QuadDesk group is deleted and created again on
  every installation. The uninstaller's copy in TEMP is QDUNTMP.EXE with
  the module name QDUNTEMP. [decided]
- **Uninstaller:** closes QuadDesk (windows come back), deletes the files,
  removes the CONTROL.INI and `load=` entries, deletes the group (DDE) and
  QUADDESK.INI. [decided]
- **Help:** WinHelp files compiled with HC31, complete, no `.SHG` images,
  context-sensitive (F1 in the pager, Help button in Preferences). Written by
  Claude after the languages are final. Topics: Contents, What is QuadDesk,
  Getting started, The pager, Switching desktops, Moving windows, The live
  icon and alerts, Preferences (one topic per group), Keyboard shortcuts,
  Troubleshooting, Installing and uninstalling. [decided]
- Help sources: `tools/mkhelp.py` generates `src/help/QUADDESK.RTF`/`.HPJ`
  and `QDESK_ES.RTF`/`.HPJ` (topic numbers in `src/helpids.h`), compiled on
  the 486 with `HELP.BAT` and HC31. Preferences topics: one per group
  (Shortcuts, When minimized, Start-up) plus an overview (D-142). [decided]
- **Readme files:** `README.TXT` (English) and `LEAME.TXT` (Spanish), plain
  text in Windows ANSI. "Known issues": full-screen DOS sessions, Cascade /
  Tile / Arrange Icons, how to recover windows if QuadDesk fails. [decided]
- **GitHub:** separate `README.md`. [decided]

## 13. Ideas for v2 (not in v1)

- "Visible on all desktops" in the extended system menu.

### After v1.0: known issues to revisit

- **Program Manager's icon in front of windows after closing one**
  (D-089). Scenario: File Manager and Clock open on desktop 1; open
  Program Manager on desktop 2 (it now belongs to 2); go back to desktop 1
  and close Clock. Program Manager's icon ends up active and drawn in
  front of File Manager. Findings from QUADDESK.LOG on the 486, to start
  from when this is picked up:
  - Windows 3.1 gives the focus to the *previously active* window when
    the active one is closed (not the next one in Z order); here that is
    Program Manager, active on desktop 2 just before switching back.
  - When QuadDesk minimizes Program Manager with SW_SHOWMINNOACTIVE, the
    icon keeps the window's place in the Z order (usually the top).
  - Correcting the focus at once does not stick while the application is
    still closing; Windows moves the focus again.
  - QuadDesk registered popup menu windows (class `#32768`) as desktop
    windows: a focus fallback chose Clock's system menu, which cannot take
    the focus. Fixed on its own before v1.0 (D-091).
  - The attempted fixes (D-083 to D-088: icon to the bottom, refocus after
    a close, user-initiated flag in QDHOOK.DLL, 250 ms delay, skipping
    menus) and the QDDEBUG.EXE diagnostic build were reverted to keep the
    tested behaviour; the code is kept outside the repository for
    reference.
- ~~**Blinking repaints every cell**~~ (D-090) — fixed before v1.0
  (D-092): only the blinking cells are repainted.
- **Program Manager handling is not fully reliable** (D-090). Its position
  in the Z order changes in some situations, and it is sometimes drawn
  wrongly in the pager cells. Related to the first item of this list.
  One case fixed before v1.0 (D-093): drawn above windows that were on
  top of it in its cell after switching to an empty desktop.
  Also: **brief flash when it is restored** (D-110). With the pager active,
  arriving at Program Manager's desktop shows Program Manager in front of
  everything (pager included) for a fraction of a second when it overlaps
  the pager. Findings: restoring a minimized window puts it on top for an
  instant even if it was placed at its depth before (D-106; the one-go placement of D-108 was reverted, D-111); Program
  Manager activates itself when restored (blocked by D-105); restoring it
  off screen (D-109, reverted) made the transition visible, and giving
  back its normal/maximized placement with SetWindowPlacement brought it
  to the top again.
- ~~**Minimized applications on every desktop**~~ (D-090) — done before
  v1.0 (D-096, D-112).
- ~~**Keep the pager visible after navigating with it**~~ (D-094) — done
  before v1.0 for shortcuts and cell clicks (D-101, D-112): an active pager
  stays active and in front. After a double click in the list, the chosen
  window gets the focus, as decided.
- **Ending a task of another desktop from the Task List** (D-120).
  "End Task" on a window of another desktop takes the user to that desktop;
  it should not. Probably the Task List activates the window before closing
  it, and QuadDesk follows the activation as for "Switch To". To
  investigate: telling "End Task" from "Switch To". **Kept as it is** (D-155): not a common scenario; the approach is noted in D-155 in case it comes back.
- **Cascade or Tile with Program Manager open on another desktop**
  (D-120). From the Task List, on a desktop other than Program Manager's
  while its window is open there: Program Manager (an icon here) is not
  arranged and stays on its desktop. Expected behaviour to be decided when
  this is picked up.
- **Program Manager still drawn in front, and its position not always
  remembered** (D-120). Part of the Program Manager item above (D-090): in
  some corner cases it is drawn above other windows and does not come
  back to its remembered position; it works well in general.

- **An application that changes its own state while parked** (D-160). A
  window parked on another desktop that minimizes itself: its icon shows,
  but restoring it opens the window off screen, because Windows saves the
  parked (off-screen) position as its normal position. One that maximizes
  itself comes to the current desktop, and off screen when restored. Only
  when the application does it by itself (the user cannot reach a parked
  window). Way to fix: correct the normal position with
  Get/SetWindowPlacement when Sync() sees the change (the branch meant
  for it in Sync() never runs, and WINREC.iconic is always FALSE since
  D-096). Test it with a QDQA button "minimize itself in 5 s".
- **Code review of 2026-12-22, ideas for later** (D-160): one function
  for "open on this desktop" (written six times with different
  conditions), one place to give the focus, the window state made explicit
  with transitions detected in Sync(), Program Manager as a small state
  machine, a "States and focus" section in tests/QA.TXT and host-side unit
  tests of the focus rule. Not urgent.

These are accepted for v1.0 and must not be forgotten: each one has to be
prepared properly (scenario, expected behaviour, design) before coding.

## 14. Delivery and repository

- Built with **Open Watcom C 2.0** (`build.sh`, `BUILD.BAT`). [decided]
- Development in five milestones: 1 core · 2 pager · 3 moving windows ·
  4 preferences, CPL and languages · 5 help, readme and setup. [decided]
- Every delivery: the project ready for git, a separate zip with the compiled
  files for testing on the 486, and a **single-line** commit message (it can
  be long). [decided]
- Releases on GitHub: the zip with the prepared files plus one or more
  floppy `.img` files. [decided]
- Version numbers use two parts, `vMAJOR.MINOR`. Each milestone is a
  pre-release: `v0.1` core, `v0.2` pager, `v0.3` pager improvements,
  `v0.4` moving windows, `v0.5` preferences/CPL/languages, `v0.6`
  help/readme/setup; `v1.0` when
  everything is finished. v0.6 went straight into v1.0 (D-157). [decided]
- Repository name: `quaddesk`. [decided]

## 15. Milestone scope

What each milestone delivers. A feature not listed here belongs to the
milestone of the section it is described in; if that is unclear, decide it
here first. [decided — D-063 to D-067]

**1 — Core (v0.1)** — done.
- Four desktops, Ctrl+Alt+Shift+arrows, parking off screen, focus memory,
  Task List and Alt+Tab, dialogs, Cascade/Tile, Program Manager rules, exit
  and recovery (sections 2, 3, 6, 9). Temporary UI: an icon titled
  `QuadDesk [N]`.

**2 — Pager (v0.2)**
- Pager window as in section 4: fixed size, 2×2 grid of 80×60 cells (96×72 since v0.5, D-138),
  thumbnails with application icons (32, 16 or empty), click a cell to
  switch, window list with counter, 5 rows, scrollbar and hover, status bar.
- One 100 ms timer plus CBT events for refreshing; repaint only on change.
- Live icon as in section 7, including the blinking of desktops with a
  pending dialog, also in the pager cells. [D-063]
- Show/hide shortcut Ctrl+Alt+Shift+Space with the smart toggle of
  section 3, with its default keys; configuring it is milestone 4. [D-064]
- Menu bar (`Options`, `Help`) and the additions to the system menu.
  `Preferences...` and the help entries are present but greyed until
  milestones 4 and 5; `About QuadDesk...` works. [D-065]
- User interface texts in English; Spanish arrives in milestone 4.
  [D-066]
- Not in this milestone: moving windows (3), preferences, "Show icon" off
  and CPL (4), help (5).

**2b — Pager improvements (v0.3)** — done (tested in QA, tests/QA.TXT)
- Minimized applications on every desktop; two lists in the pager; the
  pager while navigating; active cell colours follow the pager's title
  bar; system-modal boxes do not move the user; popup menus never managed
  (D-091 to D-107, adopted in D-112).

**3 — Moving windows (v0.4)** — done (tests/HITO3.TXT)
- Drag a real window by its title bar onto a pager cell (section 5).
- Extended system menu `Move to Desktop ▸` (section 5).
- Fix: a click on a title bar without moving must not leave a "moving"
  state.

**4 — Preferences, CPL and languages (v0.5)** — done (tests/HITO4.TXT)
- Preferences dialog (section 8), configurable shortcuts, "Show icon"
  (hidden mode and its warning), start with Windows. No sound option
  (D-122).
- Delivered in three parts, each tested on the 486 before the next
  (D-128): A, the dialog and QUADDESK.INI; B, `QDESK.CPL`; C, the
  language DLLs. Test guide `tests/HITO4.TXT`, plus QA.TXT for regression.
- `QDESK.CPL` (section 12, registration only).
- Resource DLLs `QDESKEN.DLL` and `QDESKES.DLL`, language from WIN.INI
  (section 10).

**5 — Help, readme and setup (v0.6)**
- Opening QuadDesk while it is running shows the running one, instead of
  the "already running" message (D-140).
- Review the About box (D-069).
- WinHelp help in both languages, enabling the greyed help entries and F1.
- `README.TXT` and `LEAME.TXT`.
- Setup and uninstaller (section 12).
- Native look of the pager, following the dialogs and the colour scheme,
  with or without CTL3D (D-151, adopted in D-152).

**v1.0** — everything above, tested together on the 486.

**After v1.0** — the known issues listed in section 13 ("After v1.0: known
issues to revisit").

## 16. Implementation status

| Milestone | Status |
|---|---|
| 1 — Core (v0.1) | **Done.** All tests (tests/HITO1.TXT) passed on the real 486 on 2026-11-24. Temporary UI: an icon titled `QuadDesk [N]`; messages in English only. |
| 2 — Pager (v0.2) | **Done.** All tests (tests/HITO2.TXT) passed on the real 486 on 2026-11-26. UI texts in English only. |
| 2b — Pager improvements (v0.3) | **Done.** Full QA (tests/QA.TXT) passed on the real 486 on 2026-11-27, except the known issues kept for after v1.0. |
| 3 — Moving windows (v0.4) | **Done.** All tests (tests/HITO3.TXT) passed on the real 486 on 2026-11-28; three new issues kept for after v1.0 (D-120). |
| 4 — Preferences, CPL, languages (v0.5) | **Done.** All tests (tests/HITO4.TXT, parts A, B and C) and QA.TXT passed on the real 486 on 2026-11-28. |
| 5 — Help, readme, setup (v0.6) | **Done.** All tests (tests/HITO5.TXT, parts A to D) and QA.TXT passed on the real 486 between 2026-11-30 and 2026-12-02. Released as part of v1.0, not on its own (D-157). |
| v1.0 | **Released** on 2026-12-02, after a final check of the v1.0 floppy on the 486 (install over v0.6, About, uninstall, clean install). |
| v1.1 | **Release candidate** (2026-12-22): focus after minimizing, after "Move to Desktop" and on arrival (D-158, D-159). QDFIX1 QA passed on the 486; pending: test 15 of tests/FIX1.TXT and a check of the v1.1 floppy (upgrade from 1.0, About). |
