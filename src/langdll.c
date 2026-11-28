/*
 * langdll.c - code of the language DLLs QDESKEN.DLL and QDESKES.DLL,
 * which only hold resources (qdesken.rc, qdeskes.rc).
 *
 * Copyright (c) 2026 Juan Sicilia
 * Released under the MIT License. See LICENSE.
 */
#include <windows.h>

int FAR PASCAL LibMain(HINSTANCE hInst, WORD ds, WORD heap, LPSTR cmd)
{
    (void)hInst; (void)ds; (void)heap; (void)cmd;
    return 1;
}

int FAR PASCAL _export WEP(int nParam)
{
    (void)nParam;
    return 1;
}
