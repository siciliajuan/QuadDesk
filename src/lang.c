/*
 * lang.c - language DLLs (DESIGN.md section 10, D-126, D-127)
 *
 * The DLL is loaded by full path from the directory of the module that
 * asks for it (QUADDESK.EXE or QDESK.CPL), so that no other copy found
 * first by Windows can be used by mistake.
 */
#include <windows.h>
#include "lang.h"

#define RING 6

static HINSTANCE g_res;
static char      g_ring[RING][256];
static int       g_next;
static BOOL      g_spanish;             /* the Spanish DLL is the one loaded */

BOOL LangSpanish(void)
{
    char lang[8];
    GetProfileString("intl", "sLanguage", "", lang, sizeof(lang));
    return lstrcmpi(lang, "esp") == 0 || lstrcmpi(lang, "esn") == 0;
}

static HINSTANCE LoadNextTo(HINSTANCE self, LPCSTR file)
{
    char path[144], *p, *name;
    HINSTANCE h;
    UINT old;

    GetModuleFileName(self, path, sizeof(path) - 13);
    name = path;
    for (p = path; *p; p++)
        if (*p == '\\' || *p == ':')
            name = p + 1;
    lstrcpy(name, file);
    old = SetErrorMode(SEM_NOOPENFILEERRORBOX);
    h = LoadLibrary(path);
    SetErrorMode(old);
    return h < HINSTANCE_ERROR ? NULL : h;
}

HINSTANCE LangLoad(HINSTANCE self)
{
    if (g_res)
        return g_res;
    if (LangSpanish())
        g_res = LoadNextTo(self, "QDESKES.DLL");
    g_spanish = g_res != NULL;
    if (g_res == NULL)
        g_res = LoadNextTo(self, "QDESKEN.DLL");
    return g_res;
}

BOOL LangIsSpanish(void)
{
    return g_spanish;
}

HINSTANCE LangRes(void)
{
    return g_res;
}

void LangHelp(HWND owner, HINSTANCE self, UINT cmd, DWORD data)
{
    char path[144], *p, *name;

    GetModuleFileName(self, path, sizeof(path) - 13);
    name = path;
    for (p = path; *p; p++)
        if (*p == '\\' || *p == ':')
            name = p + 1;
    lstrcpy(name, g_spanish ? "QDESK_ES.HLP" : "QUADDESK.HLP");
    WinHelp(owner, path, cmd, data);
}

LPCSTR Str(UINT id)
{
    char *buf = g_ring[g_next];
    g_next = (g_next + 1) % RING;
    buf[0] = '\0';
    if (g_res)
        LoadString(g_res, id, buf, sizeof(g_ring[0]));
    return buf;
}

void LangFree(void)
{
    if (g_res)
    {
        FreeLibrary(g_res);
        g_res = NULL;
        g_spanish = FALSE;
    }
}
