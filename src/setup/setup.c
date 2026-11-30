/*
 * setup.c - SETUP.EXE and QDUNINST.EXE for QuadDesk (D-143 to D-145)
 *
 * One source, built twice: SETUP.EXE (default) and QDUNINST.EXE
 * (-DUNINSTALL). Same style as the setup of win31-calc-unified: message
 * boxes, English and Spanish texts chosen from sLanguage in WIN.INI, and
 * Program Manager through DDEML.
 *
 * SETUP.EXE runs from the floppy:
 *   1. If QuadDesk is installed (QUADDESK.INI [Setup] Dir), it offers to
 *      update it there; otherwise it asks for the directory (C:\QUADDESK).
 *   2. QuadDesk must be closed (Setup offers to close it) and so must the
 *      Control Panel, so that no QuadDesk file is in use.
 *   3. Copies the files, registers QDESK.CPL in CONTROL.INI [MMCPL] and
 *      creates the QuadDesk group (four items, in the language of Windows).
 *   4. Records the directory in QUADDESK.INI [Setup]; the settings in that
 *      file are kept on an update.
 *
 * QDUNINST.EXE is copied to the QuadDesk directory and run from its group.
 * A running Win16 program cannot delete its own file, so it copies itself
 * to the TEMP directory and runs from there (D-145). The copy gets another
 * module name (QDUNTEMP), or Windows would run the copy as one more
 * instance of the module already in memory. Then it removes the files,
 * the directory, the group, the CONTROL.INI entry, the load= entry in
 * WIN.INI and QUADDESK.INI. Only the copy in TEMP is left.
 *
 * Copyright (c) 2026 Juan Sicilia
 * Released under the MIT License. See LICENSE.
 */
#include <windows.h>
#include <ddeml.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <direct.h>
#include <ctype.h>
#include "setupres.h"
#include "../version.h"         /* APP_VERSION */

#define INI_FILE    "QUADDESK.INI"
#define GROUP       "QuadDesk"
#define MAIN_CLASS  "QuadDeskMain"
#define WAIT_MS     10000       /* waiting for a program to close */

/* Files of a QuadDesk installation (all on the floppy, D-143) */
static const char *g_files[] = {
    "QUADDESK.EXE", "QDHOOK.DLL", "QDESK.CPL", "QDESKEN.DLL", "QDESKES.DLL",
    "QUADDESK.HLP", "QDESK_ES.HLP", "README.TXT", "LEAME.TXT", "LICENSE.TXT",
    "QDUNINST.EXE"
};
#define NUM_FILES (sizeof(g_files) / sizeof(g_files[0]))

static HINSTANCE g_hInst;
static int  g_strBase = STR_EN;
static char g_title[64];
static char g_dir[128];         /* installation directory, no final '\' */

/* ---------- strings and messages ---------- */

static void LoadStr(int id, char *buf, int len)
{
    if (!LoadString(g_hInst, g_strBase + id, buf, len))
        LoadString(g_hInst, STR_EN + id, buf, len);
}

static int Msg(int id, UINT flags)
{
    char text[400];
    LoadStr(id, text, sizeof(text));
    return MessageBox(NULL, text, g_title, flags | MB_TASKMODAL);
}

/* A message with one or two %s filled in. */
static int MsgF(int id, UINT flags, LPCSTR a, LPCSTR b)
{
    char fmt[400], text[600];
    LoadStr(id, fmt, sizeof(fmt));
    wsprintf(text, fmt, a, b);
    return MessageBox(NULL, text, g_title, flags | MB_TASKMODAL);
}

/* Same rule as QuadDesk (D-127): "esp" or "esn" is Spanish. */
static void DetectLocale(void)
{
    char buf[8];
    GetProfileString("intl", "sLanguage", "", buf, sizeof(buf));
    if (lstrcmpi(buf, "esp") == 0 || lstrcmpi(buf, "esn") == 0)
        g_strBase = STR_ES;
}

/* ---------- files ---------- */

static void Join(char *out, const char *dir, const char *name)
{
    strcpy(out, dir);
    if (out[0] && out[strlen(out) - 1] != '\\')
        strcat(out, "\\");
    strcat(out, name);
}

static int FileExists(const char *path)
{
    OFSTRUCT of;
    return OpenFile(path, &of, OF_EXIST) != HFILE_ERROR;
}

static int CopyFileTo(const char *src, const char *dst)
{
    static char buf[2048];
    FILE *in, *out;
    size_t n;
    int ok = 1;

    in = fopen(src, "rb");
    if (!in)
        return 0;
    out = fopen(dst, "wb");
    if (!out)
    {
        fclose(in);
        return 0;
    }
    while ((n = fread(buf, 1, sizeof(buf), in)) > 0)
        if (fwrite(buf, 1, n, out) != n)
        {
            ok = 0;
            break;
        }
    fclose(in);
    if (fclose(out) != 0)
        ok = 0;
    if (!ok)
        remove(dst);
    return ok;
}

/* Lets other programs run while we wait (Win16 is cooperative). */
static void Pump(void)
{
    MSG m;
    while (PeekMessage(&m, NULL, 0, 0, PM_REMOVE))
    {
        TranslateMessage(&m);
        DispatchMessage(&m);
    }
    Yield();
}

/* Waits until a module is no longer in memory, up to WAIT_MS. */
static int WaitModuleGone(LPCSTR module)
{
    DWORD start = GetTickCount();
    while (GetModuleHandle(module))
    {
        if (GetTickCount() - start > WAIT_MS)
            return 0;
        Pump();
    }
    return 1;
}

/* ---------- QuadDesk and the Control Panel must be closed ---------- */

/* QuadDesk running: offer to close it; its windows come back to the
   screen, as on any normal exit. */
static int CloseQuadDesk(void)
{
    HWND h = FindWindow(MAIN_CLASS, NULL);

    if (h == NULL)
        return 1;
    if (Msg(IDS_QD_RUNNING, MB_OKCANCEL | MB_ICONQUESTION) != IDOK)
        return 0;
    PostMessage(h, WM_CLOSE, 0, 0L);
    if (!WaitModuleGone("QUADDESK"))
    {
        Msg(IDS_QD_NOCLOSE, MB_OK | MB_ICONSTOP);
        return 0;
    }
    return 1;
}

/* Nothing of QuadDesk may stay in memory: the Control Panel keeps
   QDESK.CPL and a language DLL loaded. */
static int NothingInUse(void)
{
    while (GetModuleHandle("CONTROL"))
        if (Msg(IDS_CLOSE_CPL, MB_RETRYCANCEL | MB_ICONEXCLAMATION) != IDRETRY)
            return 0;
    while (GetModuleHandle("QDHOOK") || GetModuleHandle("QDESK") ||
           GetModuleHandle("QDESKEN") || GetModuleHandle("QDESKES"))
        if (Msg(IDS_IN_USE, MB_RETRYCANCEL | MB_ICONEXCLAMATION) != IDRETRY)
            return 0;
    return 1;
}

/* ---------- Program Manager (DDEML) ---------- */

static DWORD   g_dde;
static HCONV   g_conv;
static FARPROC g_ddeProc;

HDDEDATA CALLBACK __export DdeCallback(UINT type, UINT fmt, HCONV conv, HSZ h1, HSZ h2,
                                       HDDEDATA data, DWORD d1, DWORD d2)
{
    (void)type; (void)fmt; (void)conv; (void)h1; (void)h2; (void)data; (void)d1; (void)d2;
    return (HDDEDATA)NULL;
}

static int PmOpen(void)
{
    HSZ hsz;
    g_ddeProc = MakeProcInstance((FARPROC)DdeCallback, g_hInst);
    if (DdeInitialize(&g_dde, (PFNCALLBACK)g_ddeProc, APPCMD_CLIENTONLY, 0L) != DMLERR_NO_ERROR)
        return 0;
    hsz = DdeCreateStringHandle(g_dde, "PROGMAN", CP_WINANSI);
    g_conv = DdeConnect(g_dde, hsz, hsz, NULL);
    DdeFreeStringHandle(g_dde, hsz);
    return g_conv != NULL;
}

static void PmClose(void)
{
    if (g_conv)
        DdeDisconnect(g_conv);
    if (g_dde)
        DdeUninitialize(g_dde);
    if (g_ddeProc)
        FreeProcInstance(g_ddeProc);
    g_conv = NULL;
    g_dde = 0;
    g_ddeProc = NULL;
}

/* A synchronous XTYP_EXECUTE returns TRUE on success, not a data handle:
   it must not be freed (freeing it crashed DDEML, D-149). */
static int PmExec(const char *cmd)
{
    HDDEDATA h = DdeClientTransaction((LPBYTE)cmd, (DWORD)strlen(cmd) + 1, g_conv, NULL, 0,
                                      XTYP_EXECUTE, 10000, NULL);
    return h != NULL;
}


#ifndef UNINSTALL
/* ====================================================================== */
/*                                 SETUP                                   */
/* ====================================================================== */

BOOL CALLBACK __export DirProc(HWND dlg, UINT msg, WPARAM wParam, LPARAM lParam)
{
    char fmt[200], text[240];
    (void)lParam;

    switch (msg)
    {
    case WM_INITDIALOG:
        LoadStr(IDS_DIR_TEXT, fmt, sizeof(fmt));
        wsprintf(text, fmt, (LPSTR)APP_VERSION);
        SetDlgItemText(dlg, IDC_DIR_TEXT, text);
        SetDlgItemText(dlg, IDC_DIR_EDIT, g_dir);
        SendDlgItemMessage(dlg, IDC_DIR_EDIT, EM_LIMITTEXT, sizeof(g_dir) - 14, 0L);
        return TRUE;
    case WM_COMMAND:
        if (wParam == IDOK)
        {
            char *p;
            GetDlgItemText(dlg, IDC_DIR_EDIT, g_dir, sizeof(g_dir));
            for (p = g_dir; *p; p++)                 /* trim, upper case */
                *p = (char)toupper((unsigned char)*p);
            while (g_dir[0] && g_dir[strlen(g_dir) - 1] == ' ')
                g_dir[strlen(g_dir) - 1] = '\0';
            if (strlen(g_dir) > 3 && g_dir[strlen(g_dir) - 1] == '\\')
                g_dir[strlen(g_dir) - 1] = '\0';
            /* a full path: drive letter, colon, backslash, a name */
            if (strlen(g_dir) < 4 || g_dir[1] != ':' || g_dir[2] != '\\' ||
                !isalpha((unsigned char)g_dir[0]))
            {
                Msg(IDS_BAD_DIR, MB_OK | MB_ICONEXCLAMATION);
                SetFocus(GetDlgItem(dlg, IDC_DIR_EDIT));
                return TRUE;
            }
            EndDialog(dlg, IDOK);
            return TRUE;
        }
        if (wParam == IDCANCEL)
        {
            EndDialog(dlg, IDCANCEL);
            return TRUE;
        }
        break;
    }
    return FALSE;
}

/* Creates the directory and every missing parent. */
static int MakeDirs(const char *dir)
{
    char part[128];
    int i;

    for (i = 3; dir[i - 1]; i++)
        if (dir[i] == '\\' || dir[i] == '\0')
        {
            memcpy(part, dir, i);
            part[i] = '\0';
            mkdir(part);                 /* fails harmlessly if it exists */
        }
    Join(part, dir, "QD$TEST.$$$");      /* can we write there? */
    {
        FILE *f = fopen(part, "wb");
        if (!f)
            return 0;
        fclose(f);
        remove(part);
    }
    return 1;
}

static void CreateGroup(void)
{
    char cmd[400], name[64], file[32], path[144];

    if (!PmOpen())
    {
        MsgF(IDS_NO_PROGMAN, MB_OK | MB_ICONINFORMATION, g_dir, NULL);
        return;
    }
    /* Recreated on every installation, so its items always follow the
       directory and the language. */
    PmExec("[DeleteGroup(" GROUP ")]");
    PmExec("[CreateGroup(" GROUP ")]");

    Join(path, g_dir, "QUADDESK.EXE");
    LoadStr(IDS_ITEM_QD, name, sizeof(name));
    sprintf(cmd, "[AddItem(\"%s\",\"%s\")]", path, name);
    PmExec(cmd);

    LoadStr(IDS_HELP_FILE, file, sizeof(file));
    Join(path, g_dir, file);
    LoadStr(IDS_ITEM_HELP, name, sizeof(name));
    sprintf(cmd, "[AddItem(\"WINHELP.EXE %s\",\"%s\")]", path, name);
    PmExec(cmd);

    LoadStr(IDS_README_FILE, file, sizeof(file));
    Join(path, g_dir, file);
    LoadStr(IDS_ITEM_README, name, sizeof(name));
    sprintf(cmd, "[AddItem(\"NOTEPAD.EXE %s\",\"%s\")]", path, name);
    PmExec(cmd);

    Join(path, g_dir, "QDUNINST.EXE");
    LoadStr(IDS_ITEM_UNINST, name, sizeof(name));
    sprintf(cmd, "[AddItem(\"%s\",\"%s\")]", path, name);
    PmExec(cmd);

    PmExec("[ShowGroup(" GROUP ",1)]");
    PmClose();
}

static int Install(void)
{
    char src[144], dst[144], setupDir[144];
    FARPROC proc;
    int upgrade, i;

    /* every file must be on the floppy */
    GetModuleFileName(g_hInst, setupDir, sizeof(setupDir));
    *(strrchr(setupDir, '\\') + 1) = '\0';
    for (i = 0; i < (int)NUM_FILES; i++)
    {
        Join(src, setupDir, g_files[i]);
        if (!FileExists(src))
        {
            MsgF(IDS_NO_SOURCE, MB_OK | MB_ICONSTOP, g_files[i], NULL);
            return 0;
        }
    }

    /* installed already? (D-143) */
    GetPrivateProfileString("Setup", "Dir", "", g_dir, sizeof(g_dir), INI_FILE);
    Join(dst, g_dir, "QUADDESK.EXE");
    upgrade = g_dir[0] && FileExists(dst);
    if (upgrade)
    {
        if (MsgF(IDS_CONFIRM_UPGRADE, MB_YESNO | MB_ICONQUESTION, g_dir, APP_VERSION) != IDYES)
            return 0;
    }
    else
    {
        strcpy(g_dir, "C:\\QUADDESK");
        proc = MakeProcInstance((FARPROC)DirProc, g_hInst);
        i = DialogBox(g_hInst, MAKEINTRESOURCE(DLG_DIR + g_strBase), NULL, (DLGPROC)proc);
        FreeProcInstance(proc);
        if (i != IDOK)
            return 0;
    }

    if (!CloseQuadDesk() || !NothingInUse())
        return 0;
    if (!MakeDirs(g_dir))
    {
        MsgF(IDS_ERR_MKDIR, MB_OK | MB_ICONSTOP, g_dir, NULL);
        return 0;
    }

    /* the files */
    for (i = 0; i < (int)NUM_FILES; i++)
    {
        Join(src, setupDir, g_files[i]);
        Join(dst, g_dir, g_files[i]);
        if (!CopyFileTo(src, dst))
        {
            MsgF(IDS_ERR_COPY, MB_OK | MB_ICONSTOP, g_files[i], NULL);
            return 0;
        }
    }

    /* Control Panel, record, Program Manager */
    Join(dst, g_dir, "QDESK.CPL");
    WritePrivateProfileString("MMCPL", "QuadDesk", dst, "CONTROL.INI");
    WritePrivateProfileString("Setup", "Dir", g_dir, INI_FILE);
    WritePrivateProfileString("Setup", "Version", APP_VERSION, INI_FILE);
    CreateGroup();

    if (upgrade)
        MsgF(IDS_DONE_UPGRADE, MB_OK | MB_ICONINFORMATION, APP_VERSION, NULL);
    else
        MsgF(IDS_DONE_INSTALL, MB_OK | MB_ICONINFORMATION, g_dir, NULL);
    return 1;
}

int PASCAL WinMain(HINSTANCE hInst, HINSTANCE hPrev, LPSTR cmd, int show)
{
    (void)hPrev; (void)cmd; (void)show;
    g_hInst = hInst;
    DetectLocale();
    LoadStr(IDS_SETUP_TITLE, g_title, sizeof(g_title));
    Install();
    return 0;
}

#else
/* ====================================================================== */
/*                               UNINSTALL                                 */
/* ====================================================================== */

/* TEMP directory, or the Windows directory if there is none. */
static void TempDir(char *out, int len)
{
    const char *t = getenv("TEMP");
    if (t == NULL || !t[0])
        t = getenv("TMP");
    if (t && t[0] && (int)strlen(t) < len - 14)
        strcpy(out, t);
    else
        GetWindowsDirectory(out, len - 14);
}

/* The copy in TEMP gets the module name QDUNTEMP instead of QDUNINST
   (same length): its entry in the resident names table is a length byte
   followed by the name. */
static int RenameModule(const char *path)
{
    static char buf[2048];
    FILE *f = fopen(path, "r+b");
    size_t n, i;
    long base = 0;
    int done = 0;

    if (!f)
        return 0;
    while (!done && (n = fread(buf, 1, sizeof(buf), f)) > 0)
    {
        for (i = 0; i + 9 <= n; i++)
            if (buf[i] == 8 && memcmp(buf + i + 1, "QDUNINST", 8) == 0)
            {
                fseek(f, base + (long)i + 1, SEEK_SET);
                fwrite("QDUNTEMP", 1, 8, f);
                done = 1;
                break;
            }
        if (!done && n == sizeof(buf))
        {
            base += (long)n - 9;         /* a match may cross the boundary */
            fseek(f, base, SEEK_SET);
        }
        else if (!done)
            break;
    }
    fclose(f);
    return done;
}

/* Step 1, run from the QuadDesk directory: copy to TEMP and run there. */
static int RunFromTemp(void)
{
    char self[144], tmp[144], cmd[300];

    GetModuleFileName(g_hInst, self, sizeof(self));
    strcpy(g_dir, self);
    *strrchr(g_dir, '\\') = '\0';
    TempDir(tmp, sizeof(tmp));
    Join(tmp, tmp, "QDUNTMP.EXE");
    if (!CopyFileTo(self, tmp) || !RenameModule(tmp))
    {
        TempDir(tmp, sizeof(tmp));
        MsgF(IDS_ERR_TEMP, MB_OK | MB_ICONSTOP, tmp, NULL);
        return 0;
    }
    sprintf(cmd, "%s /REMOVE %s", tmp, g_dir);
    return WinExec(cmd, SW_SHOWNORMAL) > 32;
}

/* Is this entry of the load= line QuadDesk? (as in settings.c) */
static int IsOurEntry(const char *tok)
{
    const char *name = tok, *p;
    for (p = tok; *p; p++)
        if (*p == '\\' || *p == ':' || *p == '/')
            name = p + 1;
    return lstrcmpi(name, "QUADDESK.EXE") == 0 || lstrcmpi(name, "QUADDESK") == 0;
}

/* Removes QuadDesk from the load= line of WIN.INI. */
static void RemoveFromLoad(void)
{
    char line[256], out[256], *tok;

    GetProfileString("windows", "load", "", line, sizeof(line));
    out[0] = '\0';
    for (tok = strtok(line, " ,"); tok != NULL; tok = strtok(NULL, " ,"))
    {
        if (IsOurEntry(tok))
            continue;
        if (out[0])
            strcat(out, " ");
        strcat(out, tok);
    }
    WriteProfileString("windows", "load", out);
}

/* Step 2, run from TEMP: remove everything. */
static int Uninstall(void)
{
    char path[144], winDir[144], left[400];
    int i;

    if (MsgF(IDS_CONFIRM_UNINSTALL, MB_YESNO | MB_ICONQUESTION, g_dir, NULL) != IDYES)
        return 0;
    if (!CloseQuadDesk() || !NothingInUse())
        return 0;
    WaitModuleGone("QDUNINST");          /* the copy in the directory */

    /* files and directory */
    left[0] = '\0';
    for (i = 0; i < (int)NUM_FILES; i++)
    {
        Join(path, g_dir, g_files[i]);
        if (FileExists(path) && remove(path) != 0 && strlen(left) < sizeof(left) - 20)
        {
            strcat(left, g_files[i]);
            strcat(left, "\n");
        }
    }
    rmdir(g_dir);                        /* only if nothing else is there */

    /* entries and settings */
    WritePrivateProfileString("MMCPL", "QuadDesk", NULL, "CONTROL.INI");
    RemoveFromLoad();
    if (PmOpen())
    {
        PmExec("[DeleteGroup(" GROUP ")]");
        PmClose();
    }
    GetWindowsDirectory(winDir, sizeof(winDir));
    Join(path, winDir, INI_FILE);
    remove(path);

    if (left[0])
        MsgF(IDS_LEFT_FILES, MB_OK | MB_ICONEXCLAMATION, left, NULL);
    else
        Msg(IDS_DONE_UNINSTALL, MB_OK | MB_ICONINFORMATION);
    return 1;
}

int PASCAL WinMain(HINSTANCE hInst, HINSTANCE hPrev, LPSTR cmd, int show)
{
    (void)hPrev; (void)show;
    g_hInst = hInst;
    DetectLocale();
    LoadStr(IDS_UNINST_TITLE, g_title, sizeof(g_title));

    /* "/REMOVE <dir>": the copy in TEMP */
    if (_fstrnicmp(cmd, "/REMOVE ", 8) == 0)
    {
        _fstrncpy(g_dir, cmd + 8, sizeof(g_dir) - 1);
        g_dir[sizeof(g_dir) - 1] = '\0';
        Uninstall();
    }
    else
        RunFromTemp();
    return 0;
}
#endif
