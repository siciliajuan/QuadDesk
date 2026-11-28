#!/usr/bin/env python3
"""Generates the WinHelp sources of QuadDesk (D-142) in src/help/:
QUADDESK.RTF + QUADDESK.HPJ (English) and QDESK_ES.RTF + QDESK_ES.HPJ
(Spanish), plus HELP.BAT to compile both with HC31 on the 486.

Text markup used below:
  blank line      new paragraph
  "- " at start   list item
  **text**        bold
  [[ID|text]]     link to the topic ID (jump)
  "> " at start   a row of a two-column table: "key | description"
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, '..', 'src', 'help')

IDS = [('IDH_CONTENTS', 1), ('IDH_WHAT', 2), ('IDH_START', 3), ('IDH_PAGER', 10),
       ('IDH_SWITCH', 11), ('IDH_MOVE', 12), ('IDH_ICON', 13), ('IDH_PREFS', 20),
       ('IDH_PREFS_KEYS', 21), ('IDH_PREFS_MIN', 22), ('IDH_PREFS_START', 23),
       ('IDH_KEYS', 30), ('IDH_TROUBLE', 40), ('IDH_INSTALL', 50)]

EN = {
'title': 'QuadDesk Help',
'topics': [
('IDH_CONTENTS', 'QuadDesk Help Contents', 'contents;help', """
QuadDesk gives Windows 3.1 four virtual desktops. Choose a topic:

- [[IDH_WHAT|What is QuadDesk]]
- [[IDH_START|Getting started]]
- [[IDH_PAGER|The pager]]
- [[IDH_SWITCH|Switching desktops]]
- [[IDH_MOVE|Moving windows to another desktop]]
- [[IDH_ICON|The live icon and alerts]]
- [[IDH_PREFS|Preferences]]
- [[IDH_KEYS|Keyboard shortcuts]]
- [[IDH_TROUBLE|Troubleshooting]]
- [[IDH_INSTALL|Installing and uninstalling]]
"""),
('IDH_WHAT', 'What is QuadDesk', 'QuadDesk;virtual desktops;desktops', """
QuadDesk gives Windows 3.1 **four virtual desktops**, arranged in a 2x2 grid. Each desktop keeps its own windows, so you can keep your work in one desktop, your games in another, and so on.

When you leave a desktop, its windows are moved off the screen. They are not closed: they keep running, and they come back to the same place when you return.

QuadDesk itself, the [[IDH_PAGER|pager]], goes with you to every desktop.

Copyright \xa9 2026 Juan Sicilia. Released under the MIT License. github.com/siciliajuan/quaddesk
"""),
('IDH_START', 'Getting started', 'getting started;starting QuadDesk', """
Start QuadDesk from its group in Program Manager. The [[IDH_PAGER|pager]] appears in the top right corner of the screen.

- To go to another desktop, click its cell in the pager, or press **Ctrl+Alt+Shift** and an arrow key.
- To send a window to another desktop, drag it by its title bar and drop it on a cell of the pager.
- To show or hide QuadDesk at any time, press **Ctrl+Alt+Shift+Space**.

To have QuadDesk start with Windows, turn on [[IDH_PREFS_START|Start QuadDesk with Windows]] in Preferences.

See also: [[IDH_SWITCH|Switching desktops]], [[IDH_MOVE|Moving windows to another desktop]].
"""),
('IDH_PAGER', 'The pager', 'pager;cells;window list;minimized applications', """
The pager is the QuadDesk window. It has a fixed size at any screen resolution.

**The cells.** Each of the four cells is a desktop, drawn as the whole screen to scale, with its windows and their icons. The active desktop has its label in the colours of a title bar. Click a cell to go to that desktop. A blinking cell has a message waiting: see [[IDH_ICON|The live icon and alerts]].

**Windows on desktop N.** The first list shows the windows of the active desktop or, while the mouse pointer is over a cell, those of that desktop. Double-click a window to go to it.

**Minimized applications.** The second list shows the minimized applications. They are the same on every desktop: restoring one opens it on the current desktop. Program Manager is shown first when it is open on another desktop.

**Menus.** Options > Preferences opens the [[IDH_PREFS|Preferences]]. The Help menu opens this help, and About QuadDesk shows the version. The system menu of the pager and of its icon has Preferences and About too.

Press **F1** in the pager to open this topic.
"""),
('IDH_SWITCH', 'Switching desktops', 'switching desktops;desktops;focus;Task List;Program Manager', """
There are several ways to go to another desktop:

- Press **Ctrl+Alt+Shift** and an arrow key: up, down, left or right. If there is no desktop in that direction, nothing happens. The shortcuts can be changed in [[IDH_PREFS_KEYS|Preferences]].
- Click a cell of the [[IDH_PAGER|pager]].
- Double-click a window in the list of the pager.
- Choose a window of another desktop in the Task List (Ctrl+Esc) or with Alt+Tab: QuadDesk takes you to its desktop.

Each desktop remembers which window had the focus, and gives it back when you return.

If the pager is active when you switch, it stays active and in front.

**Program Manager** belongs to the desktop where it is open; on the other desktops it is an icon. Restoring that icon opens Program Manager on the current desktop, which becomes its desktop.
"""),
('IDH_MOVE', 'Moving windows to another desktop', 'moving windows;drag;Move to Desktop;system menu', """
**With the mouse.** Drag the window by its title bar and drop it on a cell of the [[IDH_PAGER|pager]]. The window goes back to where it was and moves to that desktop; you stay on the current one. Nothing is highlighted while you drag: Windows 3.1 does not let other programs draw while a window is being moved.

**With the keyboard.** Every window has **Move to Desktop** in its system menu: press Alt+Space, D, and the number of the desktop. The current desktop is checked.

The windows that belong to the moved window, such as its open dialog boxes, go with it.

Dialog boxes and minimized windows cannot be moved on their own: Move to Desktop is greyed and dropping them on a cell does nothing.

Program Manager can be moved too: it becomes an icon here and opens on the other desktop.
"""),
('IDH_ICON', 'The live icon and alerts', 'live icon;icon;alerts;blinking;hidden', """
When QuadDesk is minimized, its icon is a small 2x2 grid with the active desktop in blue. It changes as you switch desktops.

**Alerts.** When an application on another desktop shows a message or a dialog box, it stays with that application, on its desktop. The cell of that desktop blinks, in the pager and in the icon, until you go there.

**Show or hide QuadDesk** with Ctrl+Alt+Shift+Space:

- minimized or hidden: it is restored and comes to the front;
- open but not active: it comes to the front;
- open and active: it is minimized (or hidden).

If you turn off [[IDH_PREFS_MIN|Show icon]] in Preferences, minimizing hides QuadDesk completely. Opening QuadDesk again also shows it.
"""),
('IDH_PREFS', 'Preferences', 'preferences;settings;QUADDESK.INI;Control Panel', """
Open the preferences with Options > Preferences in the pager, from the system menu of the pager or its icon, or with the QuadDesk icon in the Control Panel.

- [[IDH_PREFS_KEYS|Shortcuts]]
- [[IDH_PREFS_MIN|When minimized]]
- [[IDH_PREFS_START|Start-up]]

Changes apply as soon as you press OK, also when you change them in the Control Panel while QuadDesk is running. Settings are kept in QUADDESK.INI, in the Windows directory.

QuadDesk is in English or in Spanish, following the language set in the Control Panel (International).
"""),
('IDH_PREFS_KEYS', 'Preferences: Shortcuts', 'shortcuts;keys;preferences;Ctrl;Alt', """
Each of the five shortcuts (Up, Down, Left, Right and Show/hide) is a combination of Ctrl, Alt and Shift with a key from the list.

When you press OK, QuadDesk checks that:

- every shortcut includes at least one of Ctrl or Alt, so it does not take a key used for typing;
- the five shortcuts are different;
- none is reserved by Windows (Ctrl+Alt+Del, Alt+Tab, Alt+Esc, Ctrl+Esc, Alt+Space).

If one is not valid, a message tells you which, and the dialog stays open.

A shortcut works only with exactly the keys chosen: with Ctrl+Alt+Up, Ctrl+Alt+Shift+Up reaches the active application.

See also: [[IDH_KEYS|Keyboard shortcuts]].
"""),
('IDH_PREFS_MIN', 'Preferences: When minimized', 'Show icon;hidden;minimized;preferences', """
**Show icon.** When it is on, minimizing QuadDesk shows its [[IDH_ICON|live icon]].

When it is off, minimizing hides QuadDesk completely: no icon, and it is not in the Task List. It can then be shown only with the show/hide shortcut, or by opening QuadDesk again, and the preferences are only available in the Control Panel. QuadDesk warns you before you turn it off.
"""),
('IDH_PREFS_START', 'Preferences: Start-up', 'start-up;Start QuadDesk with Windows;WIN.INI;load', """
**Start QuadDesk with Windows.** When it is on, QuadDesk adds itself to the load= line of WIN.INI, and Windows starts it minimized. If Show icon is off, it starts hidden.

When you turn it off, QuadDesk removes itself from that line, leaving the other programs in it as they were.
"""),
('IDH_KEYS', 'Keyboard shortcuts', 'keyboard;shortcuts;keys', """
QuadDesk shortcuts (they can be changed in [[IDH_PREFS_KEYS|Preferences]]):

> Ctrl+Alt+Shift+Up | Go to the desktop above
> Ctrl+Alt+Shift+Down | Go to the desktop below
> Ctrl+Alt+Shift+Left | Go to the desktop on the left
> Ctrl+Alt+Shift+Right | Go to the desktop on the right
> Ctrl+Alt+Shift+Space | Show or hide QuadDesk

Windows keys that work with QuadDesk:

> Alt+Space, D, 1 to 4 | Move the active window to that desktop
> Ctrl+Esc | Task List: choosing a window goes to its desktop
> Alt+Tab | Switch to another application, on any desktop
> F1 | In the pager, open this help
"""),
('IDH_TROUBLE', 'Troubleshooting', 'troubleshooting;problems;MS-DOS;Cascade;Tile;recover windows', """
**The shortcuts do nothing.** They do not work while an MS-DOS program runs full screen: switch back to Windows first (Alt+Enter or Alt+Tab). If another program uses the same keys, choose other [[IDH_PREFS_KEYS|shortcuts]].

**Cascade, Tile and Arrange Icons** in the Task List arrange every window, including those of other desktops: they all come to the current desktop. This is also a quick way to gather all your windows.

**QuadDesk stopped and some windows are missing.** If QuadDesk stops unexpectedly, the windows of other desktops stay off the screen. Start QuadDesk again: it brings back any window left off screen. Or open the Task List (Ctrl+Esc) and choose Cascade or Tile. When QuadDesk exits normally, or Windows shuts down, every window comes back on its own.

**QuadDesk does not appear.** If Show icon is off, it may be hidden: press the show/hide shortcut, or open QuadDesk again.
"""),
('IDH_INSTALL', 'Installing and uninstalling', 'install;Setup;uninstall;Uninstall QuadDesk', """
**Installing.** Run SETUP.EXE from the QuadDesk floppy disk (File > Run in Program Manager, and type A:\\SETUP). Setup copies the files to C:\\QUADDESK or the directory you choose, creates the QuadDesk group in Program Manager and adds QuadDesk to the Control Panel. If QuadDesk or the Control Panel is open, Setup asks you to close it. If an older version is installed, Setup upgrades it and keeps your settings.

**Uninstalling.** Open Uninstall QuadDesk in the QuadDesk group. It closes QuadDesk, bringing all windows back, and removes its files, its group, its Control Panel entry, its line in WIN.INI and QUADDESK.INI.
"""),
]}

ES = {
'title': 'Ayuda de QuadDesk',
'topics': [
('IDH_CONTENTS', 'Contenido de la Ayuda de QuadDesk', 'contenido;ayuda', """
QuadDesk da a Windows 3.1 cuatro escritorios virtuales. Elija un tema:

- [[IDH_WHAT|Qu\xe9 es QuadDesk]]
- [[IDH_START|Primeros pasos]]
- [[IDH_PAGER|El pager]]
- [[IDH_SWITCH|Cambiar de escritorio]]
- [[IDH_MOVE|Mover ventanas a otro escritorio]]
- [[IDH_ICON|El icono vivo y los avisos]]
- [[IDH_PREFS|Preferencias]]
- [[IDH_KEYS|Atajos de teclado]]
- [[IDH_TROUBLE|Soluci\xf3n de problemas]]
- [[IDH_INSTALL|Instalaci\xf3n y desinstalaci\xf3n]]
"""),
('IDH_WHAT', 'Qu\xe9 es QuadDesk', 'QuadDesk;escritorios virtuales;escritorios', """
QuadDesk da a Windows 3.1 **cuatro escritorios virtuales**, en una cuadr\xedcula de 2x2. Cada escritorio tiene sus propias ventanas: puede tener el trabajo en uno, los juegos en otro, y as\xed sucesivamente.

Al salir de un escritorio, sus ventanas se mueven fuera de la pantalla. No se cierran: siguen funcionando, y vuelven al mismo sitio cuando regresa.

QuadDesk, es decir, el [[IDH_PAGER|pager]], le acompa\xf1a en todos los escritorios.

Copyright \xa9 2026 Juan Sicilia. Publicado con la licencia MIT. github.com/siciliajuan/quaddesk
"""),
('IDH_START', 'Primeros pasos', 'primeros pasos;iniciar QuadDesk', """
Inicie QuadDesk desde su grupo del Administrador de programas. El [[IDH_PAGER|pager]] aparece en la esquina superior derecha de la pantalla.

- Para ir a otro escritorio, haga clic en su celda del pager, o pulse **Ctrl+Alt+May\xfas** y una tecla de flecha.
- Para mandar una ventana a otro escritorio, arr\xe1strela por su barra de t\xedtulo y su\xe9ltela sobre una celda del pager.
- Para mostrar u ocultar QuadDesk en cualquier momento, pulse **Ctrl+Alt+May\xfas+Espacio**.

Para que QuadDesk se inicie con Windows, active [[IDH_PREFS_START|Iniciar QuadDesk al arrancar Windows]] en Preferencias.

Vea tambi\xe9n: [[IDH_SWITCH|Cambiar de escritorio]], [[IDH_MOVE|Mover ventanas a otro escritorio]].
"""),
('IDH_PAGER', 'El pager', 'pager;celdas;lista de ventanas;aplicaciones minimizadas', """
El pager es la ventana de QuadDesk. Tiene un tama\xf1o fijo en cualquier resoluci\xf3n de pantalla.

**Las celdas.** Cada una de las cuatro celdas es un escritorio, dibujado como la pantalla entera a escala, con sus ventanas y sus iconos. El escritorio activo tiene su etiqueta con los colores de una barra de t\xedtulo. Haga clic en una celda para ir a ese escritorio. Una celda que parpadea tiene un mensaje pendiente: vea [[IDH_ICON|El icono vivo y los avisos]].

**Ventanas del escritorio N.** La primera lista muestra las ventanas del escritorio activo o, mientras el puntero del rat\xf3n est\xe1 sobre una celda, las de ese escritorio. Haga doble clic en una ventana para ir a ella.

**Aplicaciones minimizadas.** La segunda lista muestra las aplicaciones minimizadas. Son las mismas en todos los escritorios: al restaurar una, se abre en el escritorio actual. El Administrador de programas aparece el primero cuando est\xe1 abierto en otro escritorio.

**Men\xfas.** Opciones > Preferencias abre las [[IDH_PREFS|Preferencias]]. El men\xfa Ayuda abre esta ayuda, y Acerca de QuadDesk muestra la versi\xf3n. El men\xfa de sistema del pager y de su icono tambi\xe9n tiene Preferencias y Acerca de.

Pulse **F1** en el pager para abrir este tema.
"""),
('IDH_SWITCH', 'Cambiar de escritorio', 'cambiar de escritorio;escritorios;foco;Lista de tareas;Administrador de programas', """
Hay varias formas de ir a otro escritorio:

- Pulse **Ctrl+Alt+May\xfas** y una tecla de flecha: arriba, abajo, izquierda o derecha. Si no hay escritorio en esa direcci\xf3n, no pasa nada. Los atajos se pueden cambiar en [[IDH_PREFS_KEYS|Preferencias]].
- Haga clic en una celda del [[IDH_PAGER|pager]].
- Haga doble clic en una ventana de la lista del pager.
- Elija una ventana de otro escritorio en la Lista de tareas (Ctrl+Esc) o con Alt+Tab: QuadDesk le lleva a su escritorio.

Cada escritorio recuerda qu\xe9 ventana ten\xeda el foco, y se lo devuelve al volver.

Si el pager est\xe1 activo al cambiar de escritorio, sigue activo y delante.

**El Administrador de programas** pertenece al escritorio donde est\xe1 abierto; en los dem\xe1s es un icono. Al restaurar ese icono, el Administrador de programas se abre en el escritorio actual, que pasa a ser el suyo.
"""),
('IDH_MOVE', 'Mover ventanas a otro escritorio', 'mover ventanas;arrastrar;Mover al escritorio;men\xfa de sistema', """
**Con el rat\xf3n.** Arrastre la ventana por su barra de t\xedtulo y su\xe9ltela sobre una celda del [[IDH_PAGER|pager]]. La ventana vuelve a donde estaba y pasa a ese escritorio; usted se queda en el actual. Durante el arrastre no se resalta nada: Windows 3.1 no deja dibujar a otros programas mientras se mueve una ventana.

**Con el teclado.** Todas las ventanas tienen **Mover al escritorio** en su men\xfa de sistema: pulse Alt+Espacio, E y el n\xfamero del escritorio. El escritorio actual aparece marcado.

Las ventanas que dependen de la ventana movida, como sus cuadros de di\xe1logo abiertos, se van con ella.

Los cuadros de di\xe1logo y las ventanas minimizadas no se pueden mover por separado: Mover al escritorio aparece en gris y soltarlos sobre una celda no hace nada.

El Administrador de programas tambi\xe9n se puede mover: aqu\xed pasa a ser un icono y se abre en el otro escritorio.
"""),
('IDH_ICON', 'El icono vivo y los avisos', 'icono vivo;icono;avisos;parpadeo;oculto', """
Cuando QuadDesk est\xe1 minimizado, su icono es una peque\xf1a cuadr\xedcula de 2x2 con el escritorio activo en azul. Cambia al cambiar de escritorio.

**Avisos.** Cuando una aplicaci\xf3n de otro escritorio muestra un mensaje o un cuadro de di\xe1logo, este se queda con su aplicaci\xf3n, en su escritorio. La celda de ese escritorio parpadea, en el pager y en el icono, hasta que vaya all\xed.

**Mostrar u ocultar QuadDesk** con Ctrl+Alt+May\xfas+Espacio:

- minimizado u oculto: se restaura y pasa al frente;
- abierto pero no activo: pasa al frente;
- abierto y activo: se minimiza (o se oculta).

Si desactiva [[IDH_PREFS_MIN|Mostrar el icono]] en Preferencias, al minimizar QuadDesk se oculta por completo. Abrir QuadDesk otra vez tambi\xe9n lo muestra.
"""),
('IDH_PREFS', 'Preferencias', 'preferencias;configuraci\xf3n;QUADDESK.INI;Panel de control', """
Abra las preferencias con Opciones > Preferencias en el pager, desde el men\xfa de sistema del pager o de su icono, o con el icono de QuadDesk en el Panel de control.

- [[IDH_PREFS_KEYS|Teclas de acceso r\xe1pido]]
- [[IDH_PREFS_MIN|Al minimizar]]
- [[IDH_PREFS_START|Inicio]]

Los cambios se aplican en cuanto pulsa Aceptar, tambi\xe9n cuando los hace en el Panel de control con QuadDesk en marcha. La configuraci\xf3n se guarda en QUADDESK.INI, en el directorio de Windows.

QuadDesk est\xe1 en ingl\xe9s o en espa\xf1ol, seg\xfan el idioma elegido en el Panel de control (Internacional).
"""),
('IDH_PREFS_KEYS', 'Preferencias: Teclas de acceso r\xe1pido', 'atajos;teclas;preferencias;Ctrl;Alt', """
Cada uno de los cinco atajos (Arriba, Abajo, Izquierda, Derecha y Mostrar/ocultar) es una combinaci\xf3n de Ctrl, Alt y May\xfas con una tecla de la lista.

Al pulsar Aceptar, QuadDesk comprueba que:

- cada atajo incluye al menos una de estas teclas: Ctrl o Alt, para no quitarles a las aplicaciones una tecla que se usa al escribir;
- los cinco atajos son distintos;
- ninguno est\xe1 reservado por Windows (Ctrl+Alt+Supr, Alt+Tab, Alt+Esc, Ctrl+Esc, Alt+Espacio).

Si alguno no es v\xe1lido, un mensaje le indica cu\xe1l, y el di\xe1logo sigue abierto.

Un atajo solo funciona con exactamente las teclas elegidas: con Ctrl+Alt+Arriba, Ctrl+Alt+May\xfas+Arriba le llega a la aplicaci\xf3n activa.

Vea tambi\xe9n: [[IDH_KEYS|Atajos de teclado]].
"""),
('IDH_PREFS_MIN', 'Preferencias: Al minimizar', 'Mostrar el icono;oculto;minimizado;preferencias', """
**Mostrar el icono.** Si est\xe1 activado, al minimizar QuadDesk se ve su [[IDH_ICON|icono vivo]].

Si est\xe1 desactivado, al minimizar QuadDesk se oculta por completo: sin icono, y sin aparecer en la Lista de tareas. Entonces solo se puede mostrar con el atajo de mostrar/ocultar, o abriendo QuadDesk otra vez, y las preferencias solo est\xe1n disponibles en el Panel de control. QuadDesk le avisa antes de desactivarlo.
"""),
('IDH_PREFS_START', 'Preferencias: Inicio', 'inicio;Iniciar QuadDesk al arrancar Windows;WIN.INI;load', """
**Iniciar QuadDesk al arrancar Windows.** Si est\xe1 activado, QuadDesk se a\xf1ade a la l\xednea load= de WIN.INI, y Windows lo inicia minimizado. Si Mostrar el icono est\xe1 desactivado, se inicia oculto.

Al desactivarlo, QuadDesk se quita de esa l\xednea, y deja los dem\xe1s programas que hubiera tal como estaban.
"""),
('IDH_KEYS', 'Atajos de teclado', 'teclado;atajos;teclas', """
Atajos de QuadDesk (se pueden cambiar en [[IDH_PREFS_KEYS|Preferencias]]):

> Ctrl+Alt+May\xfas+Arriba | Ir al escritorio de arriba
> Ctrl+Alt+May\xfas+Abajo | Ir al escritorio de abajo
> Ctrl+Alt+May\xfas+Izquierda | Ir al escritorio de la izquierda
> Ctrl+Alt+May\xfas+Derecha | Ir al escritorio de la derecha
> Ctrl+Alt+May\xfas+Espacio | Mostrar u ocultar QuadDesk

Teclas de Windows que funcionan con QuadDesk:

> Alt+Espacio, E, 1 a 4 | Mover la ventana activa a ese escritorio
> Ctrl+Esc | Lista de tareas: al elegir una ventana se va a su escritorio
> Alt+Tab | Pasar a otra aplicaci\xf3n, en cualquier escritorio
> F1 | En el pager, abrir esta ayuda
"""),
('IDH_TROUBLE', 'Soluci\xf3n de problemas', 'problemas;soluci\xf3n de problemas;MS-DOS;Cascada;Mosaico;recuperar ventanas', """
**Los atajos no hacen nada.** No funcionan mientras un programa de MS-DOS ocupa la pantalla completa: vuelva primero a Windows (Alt+Intro o Alt+Tab). Si otro programa usa las mismas teclas, elija otros [[IDH_PREFS_KEYS|atajos]].

**Cascada, Mosaico y Organizar iconos** de la Lista de tareas colocan todas las ventanas, tambi\xe9n las de otros escritorios: todas pasan al escritorio actual. Es tambi\xe9n una forma r\xe1pida de reunir todas sus ventanas.

**QuadDesk se cerr\xf3 y faltan ventanas.** Si QuadDesk se cierra de forma inesperada, las ventanas de otros escritorios se quedan fuera de la pantalla. Vuelva a abrir QuadDesk: recupera las ventanas que quedaron fuera. O abra la Lista de tareas (Ctrl+Esc) y elija Cascada o Mosaico. Cuando QuadDesk se cierra con normalidad, o al salir de Windows, todas las ventanas vuelven solas.

**QuadDesk no aparece.** Si Mostrar el icono est\xe1 desactivado, puede estar oculto: pulse el atajo de mostrar/ocultar, o abra QuadDesk otra vez.
"""),
('IDH_INSTALL', 'Instalaci\xf3n y desinstalaci\xf3n', 'instalaci\xf3n;instalar;desinstalar;Desinstalar QuadDesk', """
**Instalaci\xf3n.** Ejecute SETUP.EXE desde el disquete de QuadDesk (Archivo > Ejecutar en el Administrador de programas, y escriba A:\\SETUP). El programa de instalaci\xf3n copia los archivos en C:\\QUADDESK o en el directorio que elija, crea el grupo QuadDesk en el Administrador de programas y a\xf1ade QuadDesk al Panel de control. Si QuadDesk o el Panel de control est\xe1n abiertos, le pide que los cierre. Si hay una versi\xf3n anterior instalada, la actualiza y conserva su configuraci\xf3n.

**Desinstalaci\xf3n.** Abra Desinstalar QuadDesk en el grupo QuadDesk. Cierra QuadDesk, devolviendo todas las ventanas, y elimina sus archivos, su grupo, su entrada en el Panel de control, su l\xednea en WIN.INI y QUADDESK.INI.
"""),
]}


def esc(text):
    """Plain text -> RTF: escape specials, accents as \\'xx (Windows ANSI)."""
    out = []
    for ch in text:
        if ch in '\\{}':
            out.append('\\' + ch)
        elif ord(ch) > 127:
            out.append("\\'%02x" % ch.encode('cp1252')[0])
        else:
            out.append(ch)
    return ''.join(out)


def inline(text):
    """Bold and links inside a paragraph."""
    parts = re.split(r'(\*\*.+?\*\*|\[\[[A-Z_]+\|.+?\]\])', text)
    out = []
    for p in parts:
        if p.startswith('**'):
            out.append('{\\b ' + esc(p[2:-2]) + '}')
        elif p.startswith('[['):
            tid, label = p[2:-2].split('|', 1)
            out.append('{\\uldb ' + esc(label) + '}{\\v ' + tid + '}')
        else:
            out.append(esc(p))
    return ''.join(out)


def topic(tid, title, keys, body):
    rtf = ['#{\\footnote ' + tid + '}', '${\\footnote ' + esc(title) + '}',
           'K{\\footnote ' + esc(keys) + '}',
           '\\pard\\keepn\\sb60\\sa120{\\b\\fs24 ' + esc(title) + '}\\par',
           '\\pard\\sa120']
    for para in body.strip().split('\n\n'):
        lines = para.split('\n')
        if lines[0].startswith('- '):
            for ln in lines:
                # Middle dot (Windows ANSI 0xB7) as the list mark: in every
                # Windows 3.1 font, unlike \bullet.
                rtf.append("\\pard\\fi-200\\li400\\sa60 \\'b7\\tab " + inline(ln[2:]) + '\\par')
            rtf.append('\\pard\\sa120')
        elif lines[0].startswith('> '):
            for ln in lines:
                k, d = [x.strip() for x in ln[2:].split('|', 1)]
                rtf.append('\\pard\\tx2800\\li2800\\fi-2600\\sa40 {\\b ' + esc(k) + '}\\tab ' + inline(d) + '\\par')
            rtf.append('\\pard\\sa120')
        else:
            rtf.append(inline(' '.join(lines)) + '\\par')
    rtf.append('\\page')
    return '\n'.join(rtf)


def build(lang, data, base):
    rtf = ['{\\rtf1\\ansi\\deff0', '{\\fonttbl{\\f0\\fswiss Helv;}}', '\\fs20']
    for t in data['topics']:
        rtf.append(topic(*t))
    rtf.append('}')
    with open(os.path.join(OUT, base + '.RTF'), 'wb') as f:
        f.write('\r\n'.join(rtf).encode('ascii'))
    hpj = ['; ' + base + '.HPJ - generated by tools/mkhelp.py: do not edit by hand',
           '[OPTIONS]', 'TITLE=' + data['title'], 'CONTENTS=IDH_CONTENTS',
           'COMPRESS=FALSE', 'WARNING=3', 'ERRORLOG=' + base + '.ERR', '',
           '[FILES]', base + '.RTF', '', '[MAP]']
    hpj += ['%s %d' % (n, v) for n, v in IDS]
    with open(os.path.join(OUT, base + '.HPJ'), 'wb') as f:
        f.write(('\r\n'.join(hpj) + '\r\n').encode('cp1252'))
    print(base, len(data['topics']), 'topics')


os.makedirs(OUT, exist_ok=True)
build('en', EN, 'QUADDESK')
build('es', ES, 'QDESK_ES')
with open(os.path.join(OUT, 'HELP.BAT'), 'wb') as f:
    f.write(b'@echo off\r\nrem Compiles the QuadDesk help with HC31 (on the 486).\r\n'
            b'rem Usage: HELP [path of HC31.EXE], e.g. HELP C:\\BCPP31\\BIN\\HC31\r\n'
            b'set HC=%1\r\nif "%HC%"=="" set HC=HC31\r\n'
            b'%HC% QUADDESK.HPJ\r\nif errorlevel 1 goto error\r\n'
            b'%HC% QDESK_ES.HPJ\r\nif errorlevel 1 goto error\r\n'
            b'echo Done: QUADDESK.HLP and QDESK_ES.HLP\r\ngoto end\r\n'
            b':error\r\necho *** Help compiler error: see QUADDESK.ERR or QDESK_ES.ERR ***\r\n:end\r\n')
