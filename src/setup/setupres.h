/*
 * setupres.h - resource IDs of SETUP.EXE and QDUNINST.EXE (D-143 to D-145)
 */
#ifndef SETUPRES_H
#define SETUPRES_H

/* Strings: English at STR_EN + id, Spanish at STR_ES + id */
#define STR_EN 0
#define STR_ES 100

#define IDS_SETUP_TITLE        1
#define IDS_UNINST_TITLE       2
#define IDS_NO_SOURCE          3
#define IDS_CONFIRM_UPGRADE    4
#define IDS_QD_RUNNING         5
#define IDS_QD_NOCLOSE         6
#define IDS_CLOSE_CPL          7
#define IDS_IN_USE             8
#define IDS_BAD_DIR            9
#define IDS_ERR_MKDIR         10
#define IDS_ERR_COPY          11
#define IDS_NO_PROGMAN        12
#define IDS_DONE_INSTALL      13
#define IDS_DONE_UPGRADE      14
#define IDS_ITEM_QD           15
#define IDS_ITEM_HELP         16
#define IDS_ITEM_README       17
#define IDS_ITEM_UNINST       18
#define IDS_HELP_FILE         19
#define IDS_README_FILE       20
#define IDS_CONFIRM_UNINSTALL 21
#define IDS_DONE_UNINSTALL    22
#define IDS_LEFT_FILES        23
#define IDS_ERR_TEMP          24
#define IDS_DIR_TEXT          25

/* Directory dialog: DLG_DIR + STR_EN or STR_ES */
#define DLG_DIR              200
#define IDC_DIR_TEXT         201
#define IDC_DIR_EDIT         202

#define IDI_SETUP              1

#endif
