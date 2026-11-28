/*
 * lang.h - texts of the user interface (D-126, D-127, docs/TEXTS.md)
 *
 * Every text lives in a language DLL, QDESKEN.DLL or QDESKES.DLL, next to
 * QUADDESK.EXE. The language comes from sLanguage in the [intl] section of
 * WIN.INI ("esp" or "esn": Spanish); English otherwise, and also when the
 * Spanish DLL is missing. Shared by QUADDESK.EXE and QDESK.CPL.
 */
#ifndef LANG_H
#define LANG_H

/* Pager menus (TEXTS.md section 1) */
#define IDS_M_OPTIONS   100
#define IDS_M_PREFS     101
#define IDS_M_HELP      102
#define IDS_M_CONTENTS  103
#define IDS_M_SEARCH    104
#define IDS_M_HOWTO     105
#define IDS_M_ABOUT     106

/* Pager window (section 2) */
#define IDS_DESKTOP     110
#define IDS_WINLIST     111
#define IDS_MINLIST     112

/* System menu (section 3) */
#define IDS_MOVETO      120
#define IDS_MOVEDESK    121

/* Names of the shortcuts in messages: IDS_ROW + dialog row (0..4) */
#define IDS_ROW         130

/* Modifier names in shortcuts: Ctrl, Alt, Shift */
#define IDS_MOD_CTRL    140
#define IDS_MOD_ALT     141
#define IDS_MOD_SHIFT   142

/* Named keys of the drop-down list: IDS_KEY + index (settings.c) */
#define IDS_KEY         150

/* Messages (section 5) */
#define IDS_E_NOMOD     170
#define IDS_E_RESERVED  171
#define IDS_E_DUP       172
#define IDS_E_NOICON    173
#define IDS_E_HOOKS     175

/* About and Control Panel (section 6) */
#define IDS_ABOUT_VERSION 180
#define IDS_CPL_NAME    190
#define IDS_CPL_INFO    191

/* Fixed text, English only, when no language DLL can be loaded (E7). */
#define LANG_MISSING_MSG "QuadDesk cannot find its language files " \
                         "(QDESKEN.DLL, QDESKES.DLL). Please reinstall QuadDesk."

#ifndef RC_INVOKED
#include <windows.h>

BOOL      LangSpanish(void);            /* WIN.INI asks for Spanish        */
HINSTANCE LangLoad(HINSTANCE self);     /* DLL next to self; NULL: none    */
HINSTANCE LangRes(void);                /* the loaded language DLL         */
BOOL      LangIsSpanish(void);          /* the loaded one is QDESKES.DLL   */
/* WinHelp with the help file of the language in use, next to self
   (QUADDESK.HLP or QDESK_ES.HLP, D-142). */
void      LangHelp(HWND owner, HINSTANCE self, UINT cmd, DWORD data);
LPCSTR    Str(UINT id);                 /* a text (valid for a few calls)  */
void      LangFree(void);
#endif

#endif
