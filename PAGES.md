# Web Image Monitor: pages and fields

Every page the explorer (`ricoh.explore`) found as administrator on a Ricoh IM C3000, two MP C3003s and an SP C360SNw
(December 2026), with the form fields each page has and the page it saves to. **Only names, kinds and choices are listed;
no values** (no addresses, names or locations). Pages with personal data (address book, user counters, jobs, logs) list
their fields but not their labels or choices. How to read and save a page: see DEVELOPERS.md (sections 2-4 and 12).

Paths are relative to `/web/entry/<lang>/` (administrator) or `/web/guest/<lang>/` (guest). Pages that act when opened
were not opened by the explorer; they are described in DEVELOPERS.md section 12.

93 pages.


## address


### `address/adrsCentraGet.cgi` – Central Management

Models: IM C3000 · saves to: `adrsCentraSet.cgi, adrsSetGroup.cgi, adrsSetMainte.cgi, adrsSetUser.cgi, adrsSetUserTemplate.cgi, adrsSetUserWizard.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `ecoCounterIn` | radio |  |  |
| `limitCountIn` | radio |  |  |
| `limitEnableIn` | radio |  |  |
| `loginEnableIn` | radio |  |  |
| `machineRoleIn` | select |  |  |
| `machineRoleIn#2` | hidden |  |  |
| `methodName` | hidden |  |  |
| `mode` | hidden |  |  |
| `passcodeIn` | text |  |  |
| `preMachineRole` | hidden |  |  |
| `returnValue` | hidden |  |  |
| `serverAddressIn` | text |  |  |


### `address/adrsList.cgi` – Address List (Display All Items)

Models: IM C3000, MP C3003, SP C360SNw · saves to: `adrsCentraSet.cgi, adrsSetGroup.cgi, adrsSetMainte.cgi, adrsSetUser.cgi, adrsSetUserTemplate.cgi, adrsSetUserWizard.cgi`


## scanSetting


### `scanSetting/scanSetting_getBasic.cgi` – General Settings

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `addressInit` | hidden |  |  |
| `addressPriority` | radio | Email Address, Folder |  |
| `addressSearch` | hidden |  |  |
| `folderAutoLogin` | radio | Do not Overwrite, Overwrite |  |
| `headline` | radio | index1, index2, index3 |  |
| `loginUserSender` | radio | Off, On | IM C3000 |
| `readDemandTime` | radio | Immediate, Off, On, Set Time |  |
| `readTimeSec` | hidden |  |  |
| `readTimeSec_dummy` | text |  |  |
| `scan_access` | hidden |  |  |
| `sendHistory` | select | Do not Print: Delete Oldest, Do not Print: Disable Send, Print and Delete All |  |
| `urlLang` | hidden |  |  |
| `urlProfile` | hidden |  |  |
| `urlSendDownload` | radio | Off, On | IM C3000 |

Labels shown: Email Address; External Authentication: Folder Path Overwrite Setting; Immediate; Print & Delete Scanner Journal; Selection; Set Time second(s) (3 - 30); Switch Title; Title 1; Title 2; Title 3; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Do not Overwrite; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Email Address; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / External Authentication: Folder Path Overwrite Setting; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Immediate; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Off; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / On; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / On second(s) (3 - 30); [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Print & Delete Scanner Journal; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Print & Delete Scanner Records; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Selection; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Set Time second(s) (3 - 30); [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Switch Title; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Title 1; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Title 2; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Title 3


### `scanSetting/scanSetting_getIntro.cgi` – Initial Settings

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `menuProtect` | select | Level 1, Level 2, Off |  |
| `otherSdopPermission` | hidden |  | IM C3000, MP C3003 |
| `otherSdopPermission_dummy` | radio | Available, Not Available | IM C3000, MP C3003 |
| `scan_access` | hidden |  |  |
| `scan_access2` | hidden |  |  |
| `urlLang` | hidden |  |  |
| `urlProfile` | hidden |  |  |
| `wsdAddrIndication` | hidden |  | IM C3000, MP C3003 |
| `wsdAddrIndication_dummy` | radio | Display, Do not Display | IM C3000, MP C3003 |
| `wsdDsmSetting` | hidden |  | IM C3000, MP C3003 |
| `wsdDsmSetting_dummy` | select | DSM, Do not Use, WSD | IM C3000, MP C3003 |
| `wsdOutsideReading` | hidden |  | IM C3000, MP C3003 |
| `wsdOutsideReading_dummy` | radio | Do not Prohibit, Prohibit | IM C3000, MP C3003 |

Labels shown: Available; Do not Display; Menu Protect; Prohibit; Use WSD or DSM; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Available; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Do not Display; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Menu Protect; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Prohibit; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Use WSD or DSM


### `scanSetting/scanSetting_getNormalProReg.cgi` – Default Settings for Normal Screens(Classic) on Device

Models: IM C3000, MP C3003


| Field | Kind | Choices | Models |
|---|---|---|---|
| `autoDensity` | hidden |  |  |
| `autoDensity_dummy` | radio | Off, On |  |
| `blankDetect` | hidden |  |  |
| `clPDFMode` | hidden |  | IM C3000 |
| `clPDFMode_dummy` | radio | PDF creation priority, Quality priority | IM C3000 |
| `compressScaleInfo` | hidden |  |  |
| `definition` | select | 100 dpi, 200 dpi, 300 dpi, 400 dpi, 600 dpi |  |
| `displayType` | hidden |  |  |
| `docAccumulation` | hidden |  |  |
| `docAccumulation_dummy` | select | Do not Store, Store to HDD, Store to HDD + Send, Store to Memory Storage Device |  |
| `dropoutColSet` | hidden |  |  |
| `dropoutColSet_dummy` | select | Blue, Chromatic Color, Green, Off, Red |  |
| `dropoutColWidth` | hidden |  |  |
| `dropoutColWidth_dummy` | radio | 1, 2, 3, 4, 5 |  |
| `fileAutoNaming` | hidden |  |  |
| `fileForm` | select | Multi-page: High Compression PDF, Multi-page: PDF, Multi-page: PDF/A, Multi-page: TIFF, Single Page: High Compression PDF, Single Page: PDF, Single Page: PDF/A, Single Page: TIFF/JPEG |  |
| `fixedPdfa` | hidden |  |  |
| `highCompPdfLimitCancel` | hidden |  |  |
| `msKind` | select | Auto Color Select, B & W: Text/Line Art, B & W: Text/Photo, Black & White: Photo, Black & White: Text, Full Color: Glossy Photo, Full Color: Shiny Materials, Full Color: Text/Photo, Gray Scale |  |
| `ocrLanguage` | hidden |  |  |
| `pdfLimitCancel` | hidden |  |  |
| `pdfModeInfo` | hidden |  |  |
| `preview` | hidden |  |  |
| `preview_dummy` | radio | Off, On |  |
| `scan_access` | hidden |  |  |
| `urlLang` | hidden |  |  |
| `urlProfile` | hidden |  |  |

Labels shown: On; Scan Settings / Dropout Color; Scan Settings / Narrow; Scan Settings / On; Scan Settings / Original Type; Scan Settings / Resolution; Send File Type / PDF creation priority; Send File Type / Send File Type; Store File; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / On; [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / Store File


### `scanSetting/scanSetting_getRead.cgi` – Scan Settings

Models: IM C3000, MP C3003


| Field | Kind | Choices | Models |
|---|---|---|---|
| `blankPaper` | radio | Off, On |  |
| `colorJudge` | radio | 1, 2, 3, 4, 5 |  |
| `density` | radio | 1, 2, 3, 4, 5 |  |
| `msGlassWait` | radio | Continuous Wait, Off, Set Wait Time |  |
| `msGlassWaitSec` | hidden |  |  |
| `msGlassWaitSec_dummy` | text |  |  |
| `msWaitSadf` | radio | Continuous Wait, Set Wait Time |  |
| `msWaitSadfSec` | hidden |  |  |
| `msWaitSadfSec_dummy` | text |  |  |
| `scan_access` | hidden |  |  |
| `urlLang` | hidden |  |  |
| `urlProfile` | hidden |  |  |

Labels shown: B&W; Wait Time for Next Original(s) / Continuous Wait; Wait Time for Next Original(s) / Lighter; Wait Time for Next Original(s) / Off; Wait Time for Next Original(s) / On; Wait Time for Next Original(s) / Set Wait Time second(s) (3 - 999); [Note] SSL communication is currently unavailable. The following items will be transmitted without being encrypted. / B&W


### `scanSetting/scanSetting_getSend.cgi` – Send Settings

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `blankDetectLevel` | hidden |  |  |
| `compressRatio` | hidden |  |  |
| `compressRatio_dummy` | radio | 1, 2, 3, 4, 5 |  |
| `compressScale` | radio | Off, On |  |
| `compressSet` | radio | Off, On |  |
| `compressType` | hidden |  |  |
| `compressType_dummy` | select | JBIG2, MH, MMR, MR |  |
| `defaultTitle` | radio | Host Name, Manual Entry : |  |
| `documentMail` | select | Attach to Email, Send File, Send URL Link |  |
| `folderDest` | hidden |  | IM C3000 |
| `freeStringInfo` | text |  |  |
| `highCompressPdfRatio` | hidden |  |  |
| `mailAddInfo` | radio | Off, On Language : English German French Italian Spanish Dutch Po |  |
| `mailDest` | hidden |  | IM C3000 |
| `mailMaxDivision` | hidden |  |  |
| `mailMaxDivision_dummy` | text |  |  |
| `mailSizeDivision` | radio | No, Yes (per Max. Size) Max. Number of Divisions :, Yes (per Page) |  |
| `pdfCompressMethod` | radio | JPEG, JPEG 2000 | MP C3003 |
| `pdfCompressMethodBinary` | radio | JBIG2, MMR | IM C3000 |
| `pdfCompressMethodBinary#2` | hidden |  | IM C3000 |
| `pdfCompressMethodMultiple` | radio | JPEG, JPEG 2000 | IM C3000 |
| `pdfCompressMethodMultiple#2` | hidden |  | IM C3000 |
| `pdfCompressRatio` | radio | Higher, Standard | IM C3000, MP C3003 |
| `scan_access1` | hidden |  |  |
| `scan_access2` | hidden |  |  |
| `sendMailLimit` | radio | Off, On Email Size : |  |
| `sendMailSize` | hidden |  |  |
| `sendMailSize_dummy` | text |  |  |
| `singlePageFigure` | radio | 4 Digits, 8 Digits |  |
| `urlLang` | hidden |  |  |
| `urlProfile` | hidden |  |  |
| `urlSendDeleteTime` | hidden |  | IM C3000 |
| `usableLanguage` | hidden |  | IM C3000, MP C3003 |
| `usableLanguage_dummy` | select | Brazilian Portuguese, Catalan, Czech, Danish, Dutch, English, Finnish, French, German, Greek, Hangul, Hungarian, Italian, Japanese, Norwegian, Polish, Portuguese, Russian, Simplified Chinese, Spanish, | IM C3000, MP C3003 |

Labels shown: Compression (Black & White) / On; Compression (Gray Scale/Full Color) / Low; Compression (Gray Scale/Full Color) / Off; Compression (Gray Scale/Full Color) / On; Compression Method for High Compression PDF / JPEG; Compression Method for Photo / JPEG; Compression Method for Text / MMR; Default Email Subject / Host Name; Default Email Subject / Manual Entry :; Divide & Send Email / No; Divide & Send Email / Yes (per Max. Size) Max. Number of Divisions : (2 - 500); Divide & Send Email / Yes (per Page); High Compression PDF Level / Higher; Insert Additional Email Info / Off; Insert Additional Email Info / On Language : English German French Italian Spanish Dutch Portuguese Polish Czech Swedish Finnish Hungarian Norwegian Danish Japanese Simplified Chinese Traditional Chinese Russian Greek Hangul Catalan Turkish Brazilian Portuguese; Max. Email Size / Off; Max. Email Size / On Email Size : KB (128 - 102400); Max. Email Size / On Email Size : KB (128 - 44300); No. of Digits for Single Page Files / 4 Digits; Stored File Email Method / Send File


### `scanSetting/scanSetting_getSimpleProReg.cgi` – Default Settings for Simplified Screens(Classic) on Device

Models: IM C3000, MP C3003


| Field | Kind | Choices | Models |
|---|---|---|---|
| `compressScaleInfo` | hidden |  |  |
| `definition` | select | 100 dpi, 200 dpi, 300 dpi, 400 dpi, 600 dpi |  |
| `fileForm` | select | Multi-page: High Compression PDF, Multi-page: PDF, Multi-page: PDF/A, Multi-page: TIFF, Single Page: High Compression PDF, Single Page: PDF, Single Page: PDF/A, Single Page: TIFF/JPEG |  |
| `fixedPdfa` | hidden |  |  |
| `highCompPdfLimitCancel` | hidden |  |  |
| `msKind` | select | Auto Color Select, Black & White, Full Color |  |
| `pdfLimitCancel` | hidden |  |  |
| `pdfModeInfo` | hidden |  |  |
| `scan_access` | hidden |  |  |
| `urlLang` | hidden |  |  |
| `urlProfile` | hidden |  |  |

Labels shown: Scan Settings / Original Type; Scan Settings / Resolution; Send File Type / Send File Type


## uiCustom


### `uiCustom/getApliLaunch.cgi` – Function Key Allocation/Function Priority

Models: MP C3003 · saves to: `setApliLaunch.cgi, setHome.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `functionKeyInfo` | hidden |  |  |
| `functionKeyInfo#2` | hidden |  |  |
| `functionKeyInfo#3` | hidden |  |  |
| `functionKeyInfo#4` | hidden |  |  |
| `functionKeyInfo#5` | hidden |  |  |
| `homeKind` | hidden |  |  |
| `priorityApliInfo` | hidden |  |  |

Labels shown: Function Key Allocation / Copier; Function Key Allocation / Document Server; Function Key Allocation / Function Key 1; Function Key Allocation / Function Key 2; Function Key Allocation / Function Key 3; Function Key Allocation / Function Key 4; Function Key Allocation / Function Key 5; Function Key Allocation / Function Priority; Function Key Allocation / Home; Function Key Allocation / Image; Function Key Allocation / Not Programmed; Function Key Allocation / Printer; Function Key Allocation / Scanner


### `uiCustom/getHome.cgi` – Edit Icons: Home Screen

Models: MP C3003 · saves to: `setHome.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `homeKind` | hidden |  |  |

Labels shown: Address Book Management; Copier; Document Server; Home; Image; Not Programmed; Printer; Scanner


### `uiCustom/getSetting.cgi` – Home Screen Settings

Models: MP C3003 · saves to: `setSetting.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `imageFileIn` | file |  |  |
| `imageSettingSelect` | select | Delete Image, Insert Image |  |
| `userEdit` | radio | Allow, Prohibit |  |

Labels shown: User's Own Customization


### `uiCustom/uiCustomList.cgi` – Device Home Management

Models: IM C3000, MP C3003, SP C360SNw


## webdocbox


### `webdocbox/docListPage.cgi` – Error

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `DELTE_AFTER_DOWNLOAD_GUIDE` | hidden |  | IM C3000 |
| `ThumbnailPropAttr` | hidden |  | IM C3000, MP C3003 |
| `applicationType` | hidden |  | IM C3000, MP C3003 |
| `browserTypeVal` | hidden |  | IM C3000 |
| `confirmText` | hidden |  | IM C3000, MP C3003 |
| `deleteAfterDownload` | checkbox |  | IM C3000 |
| `deleteDownload` | hidden |  | IM C3000 |
| `dummy` | hidden |  | IM C3000, MP C3003 |
| `el` | hidden |  | IM C3000, MP C3003 |
| `filter_available` | hidden |  | IM C3000, MP C3003 |
| `filter_propName` | hidden |  | IM C3000, MP C3003 |
| `filter_propValue` | hidden |  | IM C3000, MP C3003 |
| `goHome` | hidden |  | IM C3000, MP C3003 |
| `id` | hidden |  | IM C3000, MP C3003 |
| `jt` | hidden |  | IM C3000, MP C3003 |
| `matrixColSpan` | hidden |  | IM C3000, MP C3003 |
| `msgSelectFull` | hidden |  | IM C3000 |
| `offset` | hidden |  | IM C3000, MP C3003 |
| `orderBy_descendingRequested` | hidden |  | IM C3000, MP C3003 |
| `orderBy_property` | hidden |  | IM C3000, MP C3003 |
| `pages` | text |  | IM C3000, MP C3003 |
| `resultRowBlockSize` | hidden |  | IM C3000, MP C3003 |
| `searchOff_status` | hidden |  | IM C3000, MP C3003 |
| `selectCount` | text |  | IM C3000, MP C3003 |
| `selectFlags` | hidden |  | MP C3003 |
| `show` | hidden |  | IM C3000, MP C3003 |
| `subParam` | hidden |  | IM C3000, MP C3003 |
| `subReturnDsp` | hidden |  | IM C3000, MP C3003 |
| `targetDocId` | hidden |  | IM C3000, MP C3003 |
| `targetDocPassword` | hidden |  | IM C3000, MP C3003 |
| `totalCount` | hidden |  | IM C3000, MP C3003 |
| `urlLang` | hidden |  | IM C3000, MP C3003 |
| `urlProfile` | hidden |  | IM C3000, MP C3003 |
| `useInputParam` | hidden |  | IM C3000, MP C3003 |
| `useSavedParam` | hidden |  | IM C3000, MP C3003 |
| `wimToken#2` | hidden |  | MP C3003 |
| `wkAppliType` | select |  | IM C3000, MP C3003 |
| `wkBlockSize` | select |  | IM C3000, MP C3003 |
| `wkFilterName` | select |  | IM C3000, MP C3003 |
| `wkFilterValue` | text |  | IM C3000, MP C3003 |


### `webdocbox/docPrintHistory.cgi` – Document Server Print Job History

Models: IM C3000, MP C3003


| Field | Kind | Choices | Models |
|---|---|---|---|
| `baseID` | hidden |  |  |
| `number` | select |  |  |
| `position` | hidden |  |  |
| `size` | hidden |  |  |


### `webdocbox/docSendHistory.cgi` – Scanner Remote Send History

Models: IM C3000, MP C3003


| Field | Kind | Choices | Models |
|---|---|---|---|
| `baseID` | hidden |  |  |
| `number` | select |  |  |
| `page` | hidden |  |  |
| `pages` | text |  |  |
| `position` | hidden |  |  |
| `size` | hidden |  |  |
| `view` | hidden |  |  |


### `webdocbox/folderListPage.cgi` – Document Server

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `_hour` | hidden |  | IM C3000, MP C3003 |
| `_hour#2` | hidden |  | MP C3003 |
| `_min` | hidden |  | IM C3000, MP C3003 |
| `_min#2` | hidden |  | MP C3003 |
| `deleteConfirmText` | hidden |  | IM C3000, MP C3003 |
| `filterName` | hidden |  | MP C3003 |
| `filterValue` | text |  | MP C3003 |
| `filter_propName` | hidden |  | IM C3000, MP C3003 |
| `filter_propValue` | hidden |  | IM C3000, MP C3003 |
| `mode` | hidden |  | IM C3000, MP C3003 |
| `nonselectAlertText` | hidden |  | IM C3000, MP C3003 |
| `offset` | hidden |  | IM C3000, MP C3003 |
| `orderBy_descendingRequested` | hidden |  | IM C3000, MP C3003 |
| `orderBy_property` | hidden |  | IM C3000, MP C3003 |
| `pages` | text |  | MP C3003 |
| `resultRowBlockSize` | hidden |  | IM C3000, MP C3003 |
| `rowSize` | hidden |  | IM C3000, MP C3003 |
| `selectedDocIds` | hidden |  | IM C3000, MP C3003 |
| `selectedFolderId` | radio |  | MP C3003 |
| `subReturnDsp` | hidden |  | IM C3000, MP C3003 |
| `total` | hidden |  | IM C3000, MP C3003 |
| `unlockConfirmText` | hidden |  | IM C3000, MP C3003 |
| `useInputParam` | hidden |  | IM C3000, MP C3003 |
| `useSavedPropParam` | hidden |  | IM C3000, MP C3003 |


## webprinter


### `webprinter/config.cgi` – Printer Basic Settings

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `mode` | hidden |  |  |
| `penv_autocolorsense` | select | Per Job, Per Page | SP C360SNw |
| `penv_autoerrskipnv` | select | 1 minute, 10 minutes, 15 minutes, 5 minutes, Immediate, Off |  |
| `penv_autojobpromotion` | radio | Off, On | IM C3000, MP C3003 |
| `penv_autojobreset` | select | Display, Do not Display |  |
| `penv_autotraychange2` | select | Off, On |  |
| `penv_backsideprintsetting` | select | Active, Inactive |  |
| `penv_bypassconfirmdisplay` | radio | Display, Do not Display | MP C3003 |
| `penv_bypasstraysetting` | select | Any Custom Size/Type, Any Size/Type, Driver / Command (Size Discord), Driver/Command, Machine Setting(s), Machine Setting(s): Any Type |  |
| `penv_colorprofilepdf` | select | Auto, Photographic, Presentation, Solid Color, User Setting |  |
| `penv_colorprofileps` | select | Auto, Photographic, Presentation, Solid Color, User Setting |  |
| `penv_colorsettingpdf` | select | Fine, None, Super Fine |  |
| `penv_colorsettingps` | select | Fine, None, Super Fine |  |
| `penv_compresseddata` | select | Off, On | IM C3000, MP C3003 |
| `penv_copies` | text |  |  |
| `penv_courier` | select | Dark, Regular |  |
| `penv_dataformat` | select | Binary Data, TBCP |  |
| `penv_defaultprinterlang` | select | PCL, PDF, PS |  |
| `penv_dispbypasstempsetting` | select | Display, Do not Display | SP C360SNw |
| `penv_duplexnv` | select | Long Edge Bind, Off, Short Edge Bind |  |
| `penv_economodepcl` | select | Off, On | IM C3000, SP C360SNw |
| `penv_economodepdf` | select | Off, On |  |
| `penv_economodeps` | select | Off, On |  |
| `penv_edgetoedge` | select | Off, On |  |
| `penv_errordetectpages` | text |  | IM C3000, MP C3003 |
| `penv_errordisplay` | select | All, Only Important Ones | IM C3000, SP C360SNw |
| `penv_errorjobreset` | select | Off, On |  |
| `penv_errorreport` | select | Off, On |  |
| `penv_filtertext` | select | Off, On |  |
| `penv_fontchangeconfirmation` | select | Display, Do not Display | SP C360SNw |
| `penv_fontnumber` | text |  |  |
| `penv_fontsource` | select | Resident | IM C3000, MP C3003 |
| `penv_forcestoredprintmodesetting` | select | Automatically Store Jobs, Cancel All Direct Print Jobs, Off | IM C3000, MP C3003 |
| `penv_formlines` | text |  |  |
| `penv_gpscontroltestprint` | select | Off, On | IM C3000, SP C360SNw |
| `penv_imagedirection2` | select | Off, On |  |
| `penv_imagedirectionsensepdf` | select | Off, On | IM C3000, MP C3003 |
| `penv_imagedirectionsenseps` | select | Off, On | IM C3000, MP C3003 |
| `penv_imageerrorhandling` | select | Do not Print, Error Information |  |
| `penv_initialviewsetting` | select | Job List, Print Jobs | IM C3000, MP C3003 |
| `penv_iosize` | select | 128 KB, 256 KB |  |
| `penv_jobseparation` | select | Off, On | MP C3003 |
| `penv_jobtimeout` | text |  |  |
| `penv_jobtimeoutselect` | radio | Use Driver/Command, Use Machine Setting(s) |  |
| `penv_letterheadsetting` | select | Auto Detect, Off, On (Always) |  |
| `penv_mediaselection` | select | Auto Select, Select Paper Tray |  |
| `penv_memoryusage` | select | Font Priority, Frame Priority | IM C3000 |
| `penv_orientation` | select | Landscape, Portrait |  |
| `penv_outputpdf` | select | Off, On |  |
| `penv_paper` | select | 16K, 3 7/8 x 7 1/2, 4 1/8 x 9 1/2, 5 1/2 x 8 1/2, 7 1/4 x 10 1/2, 8 1/2 x 11, 8 1/2 x 12, 8 1/2 x 13, 8 1/2 x 13 2/5, 8 1/2 x 14, 8 1/4 x 13, 8 1/4 x 14, 8 x 10, 8 x 13, A4, A5, A6, B5 JIS, B6 JIS, C5 |  |
| `penv_personality` | select | Auto, PCL, PDF, PS |  |
| `penv_pitch` | text |  |  |
| `penv_poweronautoprint` | select | Do not Print, Print When Machine On | IM C3000, MP C3003 |
| `penv_ptsize` | text |  |  |
| `penv_pureblackmode` | select | Black by K (Black), Black by K (Black) -Text Only, Black/Gray by K (Black), Black/Gray by K (Black) -Text Only, Black/Gray by K-Strong UCR, CMY + K |  |
| `penv_rendermodeps` | select | Black & White, Color |  |
| `penv_reservedjobwaitingtime` | select | In Reserved Job Order, Long Wait, Medium Wait, Short Wait | IM C3000, MP C3003 |
| `penv_resolutionpclnv` | select | 300 dpi, 600 dpi Fast, 600 dpi High Quality, 600 dpi Standard |  |
| `penv_resolutionpdfnv` | select | 1200 dpi, 1200 dpi (1bit), 1200 dpi (2bit), 600 dpi Fast, 600 dpi High Quality, 600 dpi Standard, RESOLUTION_1200x1200_1BIT_P, RESOLUTION_1200x1200_2BIT_P |  |
| `penv_resolutionpsnv` | select | 1200 dpi, 1200 dpi (1bit), 1200 dpi (2bit), 600 dpi Fast, 600 dpi High Quality, 600 dpi Standard |  |
| `penv_rotatesortlimitlessrot` | select | Off, On | IM C3000, MP C3003 |
| `penv_saveddocautoclear` | radio | Off, On | IM C3000, MP C3003 |
| `penv_saveddocautocleartime` | text |  | IM C3000, MP C3003 |
| `penv_secureprinttimeout` | text |  | SP C360SNw |
| `penv_sizeoverridea4lt` | select | Auto, Off |  |
| `penv_symset` | select |  |  |
| `penv_tempdocautoclear` | radio | Off, On | IM C3000, MP C3003 |
| `penv_tempdocautocleartime` | text |  | IM C3000, MP C3003 |
| `penv_timeout` | select | 10 seconds, 15 seconds, 20 seconds, 25 seconds, 60 seconds |  |
| `penv_tray1setting` | select | Driver/Command, Machine Setting(s) |  |
| `penv_tray2setting` | select | Driver/Command, Machine Setting(s) | IM C3000, MP C3003 |
| `penv_tray3setting` | select | Driver/Command, Machine Setting(s) | IM C3000, MP C3003 |
| `penv_tray4setting` | select | Driver/Command, Machine Setting(s) | IM C3000, MP C3003 |
| `penv_traysearchmode` | select | Off, On |  |
| `penv_vptsetting` | select | Active, Inactive | IM C3000, MP C3003 |
| `penv_waittimeout` | text |  |  |
| `penv_waittimeoutselect` | radio | Use Driver/Command, Use Machine Setting(s) |  |
| `penv_whitepapersuppress` | select | Off, On |  |
| `penv_widea4` | select | Off, On |  |
| `penvrendermodepdf` | select | Black & White, Color |  |
| `str_ipdsbypassform` | hidden |  |  |
| `str_ipdsinterposer1form` | hidden |  |  |
| `str_ipdsinterposer2form` | hidden |  |  |
| `str_ipdslctform` | hidden |  |  |
| `str_ipdstray1form` | hidden |  |  |
| `str_ipdstray2form` | hidden |  |  |
| `str_ipdstray3form` | hidden |  |  |
| `str_ipdstray4form` | hidden |  |  |
| `str_ipdstray5form` | hidden |  |  |
| `str_ipdstray6form` | hidden |  |  |
| `str_ipdstray7form` | hidden |  |  |
| `str_ipdstray8form` | hidden |  | IM C3000 |
| `str_ipdstrayAform` | hidden |  | IM C3000 |

Labels shown: Host Interface / I/O Buffer; Host Interface / I/O Timeout; Host Interface / Locked Print Timeout Period; PCL Menu / Append CR to LF; PCL Menu / Courier Font; PCL Menu / Extend A4 Width; PCL Menu / Font Number; PCL Menu / Font Pitch; PCL Menu / Font Source; PCL Menu / Form Lines; PCL Menu / Nimbus Mono Font; PCL Menu / Orientation; PCL Menu / Point Size; PCL Menu / Resolution; PCL Menu / Symbol Set; PCL Menu / Toner Saving; PDF Menu / Color Profile; PDF Menu / Color Setting; PDF Menu / Orientation Auto Detect; PDF Menu / Process Color Model; PDF Menu / Resolution; PDF Menu / Reverse Order Printing; PDF Menu / Toner Saving; PS Menu / Color Profile; PS Menu / Color Setting; PS Menu / Data Format; PS Menu / Font Change Confirmation; PS Menu / Gray Reproduction; PS Menu / Job Timeout; PS Menu / Orientation Auto Detect; PS Menu / Paper Selection Method; PS Menu / Process Color Model; PS Menu / Resolution; PS Menu / Switching between 1 & 2 Sided Print Functions; PS Menu / Toner Saving; PS Menu / Wait Timeout; PS Menu / second(s) later; System / Auto Cancel Confirmation for PDL Error Job; System / Auto Cancel for Print Job(s) on Error; System / Auto Continue; System / Auto Delete Stored Print Jobs; System / Auto Delete Temporary Print Jobs; System / B&W Page Detect; System / Blank Page Print; System / Copies; System / Duplex; System / Error Display Setting; System / Job Separation; System / Jobs Not Printed As Machine Was Off; System / Letterhead Setting; System / Memory Overflow; System / Memory Usage; System / Page Size; System / Print Compressed Data; System / Print Error Report; System / Printer Language; System / Reserved Job Waiting Time; System / Rotate Sort: Auto Paper Continue; System / Rotate by 180 Degrees; System / Sub Paper Size …


### `webprinter/errorHistory.cgi` – Printer Error Log

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `mode` | hidden |  |  |
| `notDefault` | hidden |  |  |
| `number` | select | 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 5, 6, 7, 8, 9 |  |
| `offset` | hidden |  |  |
| `position` | hidden |  |  |
| `size` | hidden |  |  |
| `view` | hidden | All, Hold Print, Locked Print, Sample Print, Stored Print |  |
| `view#2` | hidden |  |  |

Labels shown: 1/1; Total Jobs


### `webprinter/filesystem.cgi` – Permissions for Printer Language to Operate File System

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `mode` | hidden |  |  |
| `penv_filesystemaccesspdfps` | radio | Do not Permit, Permit |  |
| `penv_filesystemaccesspjl` | radio | Do not Permit, Permit |  |

Labels shown: PDF; PDF, PostScript; PJL; Printer Language


### `webprinter/jobHistory.cgi` – Printer Job History

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `baseID` | hidden |  |  |
| `baseIndex` | hidden |  |  |
| `number` | select | 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 5, 6, 7, 8, 9 |  |
| `operate` | hidden |  |  |
| `position` | hidden |  |  |
| `scene` | hidden |  |  |
| `size` | hidden |  |  |

Labels shown: Go to [Printer: Print Jobs] >> / 1/1; Go to [Printer: Print Jobs] >> / Total Jobs; Page(s) / 1


### `webprinter/replacePCL.cgi` – Tray Parameters (PCL)

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `bypass` | text |  |  |
| `bypass#2` | text |  |  |
| `bypass#3` | text |  |  |
| `mode` | hidden |  |  |
| `tray1` | text |  |  |
| `tray1#2` | text |  |  |
| `tray1#3` | text |  |  |
| `tray2` | text |  | IM C3000, MP C3003 |
| `tray2#2` | text |  | IM C3000, MP C3003 |
| `tray2#3` | text |  | IM C3000, MP C3003 |
| `tray3` | text |  | IM C3000, MP C3003 |
| `tray3#2` | text |  | IM C3000, MP C3003 |
| `tray3#3` | text |  | IM C3000, MP C3003 |
| `tray4` | text |  | IM C3000, MP C3003 |
| `tray4#2` | text |  | IM C3000, MP C3003 |
| `tray4#3` | text |  | IM C3000, MP C3003 |
| `trayall` | text |  |  |
| `trayall#2` | text |  |  |
| `trayall#3` | text |  |  |

Labels shown: Auto Select; Bypass Tray; Input Tray; Tray 1; Tray 2; Tray 3; Tray 4


### `webprinter/replacePS.cgi` – Tray Parameters (PS)

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `bypass` | text |  |  |
| `bypass#2` | text |  |  |
| `bypass#3` | text |  |  |
| `mode` | hidden |  |  |
| `tray1` | text |  |  |
| `tray1#2` | text |  |  |
| `tray1#3` | text |  |  |
| `tray2` | text |  | IM C3000, MP C3003 |
| `tray2#2` | text |  | IM C3000, MP C3003 |
| `tray2#3` | text |  | IM C3000, MP C3003 |
| `tray3` | text |  | IM C3000, MP C3003 |
| `tray3#2` | text |  | IM C3000, MP C3003 |
| `tray3#3` | text |  | IM C3000, MP C3003 |
| `tray4` | text |  | IM C3000, MP C3003 |
| `tray4#2` | text |  | IM C3000, MP C3003 |
| `tray4#3` | text |  | IM C3000, MP C3003 |

Labels shown: Bypass Tray; Input Tray; Tray 1; Tray 2; Tray 3; Tray 4


### `webprinter/replaceRPDL.cgi` – Tray Parameters (RPDL)

Models: MP C3003


| Field | Kind | Choices | Models |
|---|---|---|---|
| `mode` | hidden |  |  |


### `webprinter/storedJob.cgi` – Print Job List

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `Copies` | hidden |  |  |
| `baseID` | hidden |  |  |
| `exec` | hidden |  |  |
| `mode` | hidden |  |  |
| `notDefault` | hidden |  |  |
| `number` | select |  |  |
| `position` | hidden |  |  |
| `selectedCount` | text |  |  |
| `selectedType` | hidden |  |  |
| `selectedUserID` | select |  |  |
| `size` | hidden |  |  |
| `targetID` | hidden |  |  |
| `totalCount` | hidden |  |  |
| `typeExisted` | hidden |  |  |
| `typeOnly` | hidden |  |  |
| `view` | select |  | IM C3000, MP C3003 |


### `webprinter/virtual.cgi` – Virtual Printer Settings

Models: IM C3000, MP C3003


| Field | Kind | Choices | Models |
|---|---|---|---|
| `appletalkVPNameForJS` | hidden |  |  |
| `netwareVPNameForJS` | hidden |  |  |
| `nonameVPNameForJS` | hidden |  |  |
| `operate` | hidden |  |  |
| `preScene` | hidden |  |  |
| `scene` | hidden |  |  |
| `targetID` | hidden | 1 |  |

Labels shown: Go to [Basic Settings] >> / Change; Go to [Basic Settings] >> / Number of Virtual Printers; Protocol / Default


## websys


### `websys/IEEE8021X/getIEEE8021XConfig.cgi` – IEEE 802.1X

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setIEEE8021XConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `event` | hidden |  |  |
| `ieee8021xCheckCaCert` | radio | Off, On |  |
| `ieee8021xDomain` | text |  |  |
| `ieee8021xEapAuth` | select | EAP-TLS, EAP-TTLS, LEAP, PEAP |  |
| `ieee8021xImca` | radio | Off, On |  |
| `ieee8021xSrvID` | text |  |  |
| `ieee8021xSubDomain` | radio | Off, On |  |
| `ieee8021xUserName` | text |  |  |
| `pageState` | hidden |  |  |
| `phase2Peap` | select | MSCHAPv2, TLS |  |
| `phase2Ttls` | select | CHAP, MD5, MSCHAP, MSCHAPv2, PAP |  |

Labels shown: Values in parentheses( ) indicate current operating parameters. / Domain Name; Values in parentheses( ) indicate current operating parameters. / EAP Type; Values in parentheses( ) indicate current operating parameters. / EAP-TTLS; Values in parentheses( ) indicate current operating parameters. / IEEE 802.1X Client Certificate Status; Values in parentheses( ) indicate current operating parameters. / On Off; Values in parentheses( ) indicate current operating parameters. / PEAP; Values in parentheses( ) indicate current operating parameters. / Password; Values in parentheses( ) indicate current operating parameters. / Phase 2 User Name; Values in parentheses( ) indicate current operating parameters. / Server ID; Values in parentheses( ) indicate current operating parameters. / User Name; [Note] If the settings are incorrect, you may not be able to connect to the network. / Domain Name; [Note] If the settings are incorrect, you may not be able to connect to the network. / EAP Type; [Note] If the settings are incorrect, you may not be able to connect to the network. / EAP-TTLS; [Note] If the settings are incorrect, you may not be able to connect to the network. / IEEE 802.1X Client Certificate Status; [Note] If the settings are incorrect, you may not be able to connect to the network. / On Off; [Note] If the settings are incorrect, you may not be able to connect to the network. / PEAP; [Note] If the settings are incorrect, you may not be able to connect to the network. / Password; [Note] If the settings are incorrect, you may not be able to connect to the network. / Phase 2 User Name; [Note] If the settings are incorrect, you may not be able to connect to the network. / Server ID; [Note] If the settings are incorrect, you may not be able to connect to the network. / User Name


### `websys/adrsSearchSetting/getAdrsSearchSetting.cgi` – Conditions to Search Address Book

Models: IM C3000, SP C360SNw · saves to: `setAdrsSearchSetting.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `adrsSearchComNameL` | select |  |  |
| `adrsSearchCondL` | select |  |  |
| `adrsSearchFaxNum` | hidden |  |  |
| `adrsSearchFaxNumL` | select |  |  |
| `adrsSearchFolder` | select |  |  |
| `adrsSearchMail` | select |  |  |
| `adrsSearchMailL` | select |  |  |
| `adrsSearchName` | select |  |  |
| `adrsSearchNameL` | select |  |  |
| `adrsSearchPostNameL` | select |  |  |
| `adrsSearchUserCode` | select |  |  |


### `websys/atRemote/atRemoteFirmwareGet.cgi` – Update Remote Communication Gate Firmware

Models: IM C3000, MP C3003, SP C360SNw · saves to: `atRemoteFirmwareSet.cgi`

Labels shown: Status


### `websys/atRemote/atRemoteProxyGet.cgi` – Remote Communication Gate Proxy Server

Models: IM C3000, MP C3003, SP C360SNw · saves to: `atRemoteProxySet.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `address` | text |  |  |
| `enableProxy` | radio | Disable, Enable |  |
| `portNo` | text |  |  |
| `userName` | text |  |  |

Labels shown: Remote Communication Gate Proxy / Password; Remote Communication Gate Proxy / Port Number; Remote Communication Gate Proxy / Proxy Address; Remote Communication Gate Proxy / Remote Communication Gate Proxy Server; Remote Communication Gate Proxy / User Name


### `websys/atRemote/atRemoteSetupGet.cgi` – Remote Communication Gate Setup

Models: IM C3000, MP C3003, SP C360SNw · saves to: `atRemoteSetupRefer.cgi, atRemoteSetupRegist.cgi, atRemoteSetupSet.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `letterNo` | text |  |  |

Labels shown: Confirm / Request No.; Confirm / Status


### `websys/config/airPrintGet.cgi` – AirPrint

Models: IM C3000, MP C3003, SP C360SNw · saves to: `airPrintSet.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `airPrintIn` | radio | Active, Inactive Bonjour Service Name : |  |
| `bonjourServiceNameIn` | text |  |  |
| `locLatitudeIn` | text |  |  |
| `locLongitudeIn` | text |  |  |
| `sysLocationIn` | text |  |  |

Labels shown: Summary / AirPrint; Summary / Bonjour Service Name; Summary / Latitude; Summary / Latitude/Longitude; Summary / Location; Summary / Longitude


### `websys/config/funcAvailGet.cgi` – Restrict Application Functions

Models: IM C3000 · saves to: `funcAvailSet.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `copyBWbox` | checkbox | Black & White |  |
| `copyFCbox` | checkbox | Full Color |  |
| `copyRadio` | radio | Full Color/Auto Color Selection, Limit to Auto Color Selection |  |
| `docBWbox` | checkbox | Black & White |  |
| `docFCbox` | checkbox | Full Color |  |
| `docRadio` | radio | Full Color/Auto Color Selection, Limit to Auto Color Selection |  |
| `funcAvail` | hidden |  |  |
| `funcAvail#2` | hidden |  |  |
| `funcAvail#3` | hidden |  |  |
| `funcAvail#4` | hidden |  |  |
| `funcDisable` | hidden |  |  |
| `funcDisable#2` | hidden |  |  |
| `funcDisable#3` | hidden |  |  |
| `funcDisable#4` | hidden |  |  |
| `printBWbox` | checkbox | Black & White |  |
| `printFCbox` | checkbox | Full Color |  |
| `scanBSbox` | checkbox | Gray Scale |  |
| `scanBWbox` | checkbox | Black & White |  |
| `scanFCbox` | checkbox | Full Color |  |
| `scanFolderbox` | checkbox | Send to Folder |  |
| `scanMailbox` | checkbox | Send Email |  |
| `scanRadio` | radio | Full Color/Auto Color Selection, Limit to Auto Color Selection |  |

Labels shown: Copier / Available Functions; Copier / Color Copy Mode Limitation; Document Server / Available Functions; Document Server / Color Scan Mode Limitation; Printer / Available Functions; Scanner / Available Functions (Emailing Method); Scanner / Available Functions (Original Type); Scanner / Color Scanning Mode Limitation


### `websys/config/getAdminAuthenticationManager.cgi` – Administrator Authentication Management

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setAdminAuthenticationManager.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `documentApplyItem` | checkbox | Administrator Tools |  |
| `documentApplyItem#2` | hidden |  |  |
| `documentApplyItemEdit` | hidden |  |  |
| `isDocumentAuthentication` | radio | Off, On |  |
| `isMachineAuthentication` | radio | Off, On |  |
| `isNetworkAuthentication` | radio | Off, On |  |
| `isUserAuthentication` | radio | Off, On |  |
| `machineApplyItem` | checkbox | General Features |  |
| `machineApplyItem#2` | checkbox | Tray Paper Settings |  |
| `machineApplyItem#3` | checkbox | Timer Settings |  |
| `machineApplyItem#4` | checkbox | Interface |  |
| `machineApplyItem#5` | checkbox | File Transfer |  |
| `machineApplyItem#6` | checkbox | Administrator Tools |  |
| `machineApplyItem#7` | checkbox | Maintenance |  |
| `machineApplyItem#8` | hidden |  |  |
| `machineApplyItemEdit` | hidden |  |  |
| `machineApplyItemEdit#2` | hidden |  |  |
| `machineApplyItemEdit#3` | hidden |  |  |
| `machineApplyItemEdit#4` | hidden |  |  |
| `machineApplyItemEdit#5` | hidden |  |  |
| `machineApplyItemEdit#6` | hidden |  |  |
| `machineApplyItemEdit#7` | hidden |  |  |
| `networkApplyItem` | checkbox | File Transfer |  |
| `networkApplyItem#2` | checkbox | Interface |  |
| `networkApplyItem#3` | checkbox | Administrator Tools |  |
| `networkApplyItem#4` | hidden |  |  |
| `networkApplyItemEdit` | hidden |  |  |
| `networkApplyItemEdit#2` | hidden |  |  |
| `networkApplyItemEdit#3` | hidden |  |  |
| `userApplyItem` | checkbox | Administrator Tools |  |
| `userApplyItem#2` | hidden |  |  |
| `userApplyItemEdit` | hidden |  |  |
| `wimToken#2` | hidden |  |  |

Labels shown: Available Settings for File Administrator; Available Settings for Machine Administrator; Available Settings for Network Administrator; Available Settings for User Administrator; Interface; Maintenance; On Off


### `websys/config/getCpyCopyPattern.cgi` – Unauthorized Copy Prevention: Copier

Models: IM C3000, MP C3003 · saves to: `setCpyCopyPattern.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `copyPattern` | select | Off, On: User Can Change Some Settings, On: User Cannot Change Settings |  |
| `copyPatternAngle` | text |  |  |
| `copyPatternColor` | select | Black, Cyan, Magenta |  |
| `copyPatternDensity` | select | 1 (Light), 1 (Lightest), 2 (Lighter), 3 (Nomal), 4 (Darker), 5 (Dark), 5 (Darkest) |  |
| `copyPatternEffectGuard` | select | Background Only, Text and Background |  |
| `copyPatternEffectPattern` | select | Background Only, Reverse Patterns (Text/Background), Text Only, Text and Background |  |
| `copyPatternFontSize` | text |  |  |
| `copyPatternLineSpace` | text |  |  |
| `copyPatternMask` | select | None, Type 1, Type 10, Type 2, Type 3, Type 4, Type 5, Type 6, Type 7, Type 8, Type 9 |  |
| `copyPatternPosition` | select | Bottom Center, Bottom Left, Bottom Right, Center, Top Center, Top Left, Top Right |  |
| `copyPatternText` | select | Date & Time, User Name, User Name + Date & Time, User Text 1, User Text 2 |  |
| `copyPatternTextRepeat` | radio | Off, On |  |
| `copyPatternTextUserDefined1` | text |  |  |
| `copyPatternTextUserDefined2` | text |  |  |
| `copyPatternType` | radio | Data Security for Copying, Unauthorized Copy Prevention for Pattern |  |

Labels shown: Compulsory Unauthorized Copy Prevention; Mask Type for Pattern/Density/Effect / Data Security for Copying Effect; Mask Type for Pattern/Density/Effect / Mask Type for Pattern; Mask Type for Pattern/Density/Effect / Pattern Color; Mask Type for Pattern/Density/Effect / Pattern Density; Mask Type for Pattern/Density/Effect / Unauthorized Copy Prevention of Patterns Result; Prevention Text Settings / Carriage Return Space; Prevention Text Settings / Point Size; Prevention Text Settings / Repeat Text; Prevention Text Settings / Text Angle; Prevention Text Settings / Text Position; Prevention Text Settings / Text Selection; Prevention Text Settings / User Text 1; Prevention Text Settings / User Text 2; Unauthorized Copy Prevention Type


### `websys/config/getDateTimeConfig.cgi` – Date/Time

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setDateTimeConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `OffSetHourOut` | select | 0, 1, 2, 3, 4, 5, 6, 7, 8, 9 | IM C3000, SP C360SNw |
| `OffSetMinOut` | select | 0, 10, 20, 30, 40, 50 | IM C3000, SP C360SNw |
| `SummerEnable` | radio | Active, Inactive | IM C3000, SP C360SNw |
| `SummerEndMonth` | select | 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 | IM C3000, SP C360SNw |
| `SummerEndTerm` | select | 1, 2, 3, 4, 5 | IM C3000, SP C360SNw |
| `SummerEndTime` | hidden |  | IM C3000, SP C360SNw |
| `SummerEndWeek` | select | Friday, Monday, Saturday, Sunday, Thursday, Tuesday, Wednesday | IM C3000, SP C360SNw |
| `SummerStartMonth` | select | 1, 10, 11, 12, 2, 3, 4, 5, 6, 7, 8, 9 | IM C3000, SP C360SNw |
| `SummerStartTerm` | select | 1, 2, 3, 4, 5 | IM C3000, SP C360SNw |
| `SummerStartTime` | hidden |  | IM C3000, SP C360SNw |
| `SummerStartWeek` | select | Friday, Monday, Saturday, Sunday, Thursday, Tuesday, Wednesday | IM C3000, SP C360SNw |
| `machineDestination` | hidden |  | IM C3000, SP C360SNw |
| `rebootConfirmed` | hidden |  |  |
| `rtcDate` | checkbox | Apply |  |
| `rtcDate_day` | text |  |  |
| `rtcDate_month` | text |  |  |
| `rtcDate_year` | text |  |  |
| `rtcTime` | checkbox | Apply |  |
| `rtcTime_hour` | text |  |  |
| `rtcTime_min` | text |  |  |
| `rtcTime_sec` | hidden |  |  |
| `sntpInterval` | hidden |  |  |
| `sntpInterval_boolean` | radio | Constant Intervals, When Printer On |  |
| `sntpInterval_edit` | text |  |  |
| `sntpServerAddress` | text |  |  |
| `summerend_Time` | select | 0, 1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 2, 20, 21, 22, 23, 3, 4, 5, 6, 7, 8, 9 | IM C3000, SP C360SNw |
| `summerstart_Time` | select | 0, 1, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 2, 20, 21, 22, 23, 3, 4, 5, 6, 7, 8, 9 | IM C3000, SP C360SNw |
| `timeZone_hour` | select |  |  |
| `timeZone_min` | text |  |  |

Labels shown: Constant Intervals When Printer On; Daylight Saving Time / Daylight Saving Time Settings; Daylight Saving Time / End Date/Time; Daylight Saving Time / Offset Time; Daylight Saving Time / Start Date/Time; SNTP Server Name; Set Date; Set Time; Time Zone; minute(s)


### `websys/config/getDeviceList.cgi` – Program/Change USB Device List

Models: IM C3000 · saves to: `setDeviceList.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `productID` | hidden |  |  |
| `productID#10` | hidden |  |  |
| `productID#2` | hidden |  |  |
| `productID#3` | hidden |  |  |
| `productID#4` | hidden |  |  |
| `productID#5` | hidden |  |  |
| `productID#6` | hidden |  |  |
| `productID#7` | hidden |  |  |
| `productID#8` | hidden |  |  |
| `productID#9` | hidden |  |  |
| `productID1` | text |  |  |
| `productID10` | text |  |  |
| `productID2` | text |  |  |
| `productID3` | text |  |  |
| `productID4` | text |  |  |
| `productID5` | text |  |  |
| `productID6` | text |  |  |
| `productID7` | text |  |  |
| `productID8` | text |  |  |
| `productID9` | text |  |  |
| `vendorID` | hidden |  |  |
| `vendorID#10` | hidden |  |  |
| `vendorID#2` | hidden |  |  |
| `vendorID#3` | hidden |  |  |
| `vendorID#4` | hidden |  |  |
| `vendorID#5` | hidden |  |  |
| `vendorID#6` | hidden |  |  |
| `vendorID#7` | hidden |  |  |
| `vendorID#8` | hidden |  |  |
| `vendorID#9` | hidden |  |  |
| `vendorID1` | text |  |  |
| `vendorID10` | text |  |  |
| `vendorID2` | text |  |  |
| `vendorID3` | text |  |  |
| `vendorID4` | text |  |  |
| `vendorID5` | text |  |  |
| `vendorID6` | text |  |  |
| `vendorID7` | text |  |  |
| `vendorID8` | text |  |  |
| `vendorID9` | text |  |  |

Labels shown: Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 1; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 10; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 2; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 3; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 4; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 5; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 6; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 7; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 8; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device 9; Enter hexadecimal numbers (0 - 9, a - f, A - F) with a maximum of 4 digits for each ID. / Device No.


### `websys/config/getDocCopyPattern.cgi` – Unauthorized Copy Prevention: Document Server

Models: IM C3000, MP C3003 · saves to: `setDocCopyPattern.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `copyPattern` | select | Off, On: User Can Change Some Settings, On: User Cannot Change Settings |  |
| `copyPatternAngle` | text |  |  |
| `copyPatternColor` | select | Black, Cyan, Magenta |  |
| `copyPatternDensity` | select | 1 (Light), 1 (Lightest), 2 (Lighter), 3 (Nomal), 4 (Darker), 5 (Dark), 5 (Darkest) |  |
| `copyPatternEffectGuard` | select | Background Only, Text and Background |  |
| `copyPatternEffectPattern` | select | Background Only, Reverse Patterns (Text/Background), Text Only, Text and Background |  |
| `copyPatternFontSize` | text |  |  |
| `copyPatternLineSpace` | text |  |  |
| `copyPatternMask` | select | None, Type 1, Type 10, Type 2, Type 3, Type 4, Type 5, Type 6, Type 7, Type 8, Type 9 |  |
| `copyPatternPosition` | select | Bottom Center, Bottom Left, Bottom Right, Center, Top Center, Top Left, Top Right |  |
| `copyPatternText` | select | Date & Time, User Name, User Name + Date & Time, User Text 1, User Text 2 |  |
| `copyPatternTextRepeat` | radio | Off, On |  |
| `copyPatternTextUserDefined1` | text |  |  |
| `copyPatternTextUserDefined2` | text |  |  |
| `copyPatternType` | radio | Data Security for Copying, Unauthorized Copy Prevention for Pattern |  |

Labels shown: Compulsory Unauthorized Copy Prevention; Mask Type for Pattern/Density/Effect / Data Security for Copying Effect; Mask Type for Pattern/Density/Effect / Mask Type for Pattern; Mask Type for Pattern/Density/Effect / Pattern Color; Mask Type for Pattern/Density/Effect / Pattern Density; Mask Type for Pattern/Density/Effect / Unauthorized Copy Prevention of Patterns Result; Prevention Text Settings / Carriage Return Space; Prevention Text Settings / Point Size; Prevention Text Settings / Repeat Text; Prevention Text Settings / Text Angle; Prevention Text Settings / Text Position; Prevention Text Settings / Text Selection; Prevention Text Settings / User Text 1; Prevention Text Settings / User Text 2; Unauthorized Copy Prevention Type


### `websys/config/getEcoCounterConfig.cgi` – Eco-friendly Counter Period/Administrator Message

Models: IM C3000, MP C3003 · saves to: `setEcoCounterConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `adminMegChoice` | select | Fixed Message 1, Fixed Message 2, User Message |  |
| `adminMsgChoiceInitVal` | hidden |  |  |
| `counterTerm` | select | Do not Count, Per Month, Per Week, Specify Days |  |
| `enableDisplay` | radio | Off, On |  |
| `fix11Msg` | hidden |  |  |
| `fix12Msg` | hidden |  |  |
| `fix13Msg` | hidden |  |  |
| `fix21Msg` | hidden |  |  |
| `fix22Msg` | hidden |  |  |
| `fix23Msg` | hidden |  |  |
| `freeMsg1` | text |  |  |
| `freeMsg2` | text |  |  |
| `freeMsg3` | text |  |  |
| `freeMsgGaid` | hidden |  |  |
| `plotterColorModel` | hidden |  |  |
| `rwMode` | hidden |  |  |
| `termDay` | text |  |  |
| `tmpDisplayTiming` | hidden |  |  |
| `tmpFreeMsg1` | hidden |  |  |
| `tmpFreeMsg2` | hidden |  |  |
| `tmpFreeMsg3` | hidden |  |  |

Labels shown: Administrator Message / Administrator Message; Administrator Message / Line 1; Administrator Message / Line 2; Administrator Message / Line 3; Count Period; Count Period (Days); Display Information Screen


### `websys/config/getEmailNotifyConfig.cgi` – Auto Email Notification

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setEmailNotifyConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `doNotify` | checkbox | Notify |  |
| `doNotify#10` | checkbox | Notify |  |
| `doNotify#11` | checkbox | Notify |  |
| `doNotify#12` | checkbox | Notify |  |
| `doNotify#13` | checkbox | Notify |  |
| `doNotify#14` | checkbox | Notify |  |
| `doNotify#15` | checkbox | Notify |  |
| `doNotify#16` | checkbox | Notify |  |
| `doNotify#17` | checkbox | Notify |  |
| `doNotify#18` | checkbox | Notify |  |
| `doNotify#19` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#2` | checkbox | Notify |  |
| `doNotify#20` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#21` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#22` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#23` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#24` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#25` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#26` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#27` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#28` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#29` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#3` | checkbox | Notify |  |
| `doNotify#30` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#31` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#32` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#33` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#34` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#35` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#36` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#37` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#38` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#39` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#4` | checkbox | Notify |  |
| `doNotify#40` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#41` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#42` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#43` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#44` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#45` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#46` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#47` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#48` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#49` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#5` | checkbox | Notify |  |
| `doNotify#50` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#51` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#52` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#53` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#54` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#55` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#56` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#57` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#58` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#59` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#6` | checkbox | Notify |  |
| `doNotify#60` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#61` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#62` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#63` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#64` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#65` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#66` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#67` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#68` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#69` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#7` | checkbox | Notify |  |
| `doNotify#70` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#71` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#72` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#73` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#74` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#75` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#76` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#77` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#78` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#79` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#8` | checkbox | Notify |  |
| `doNotify#80` | checkbox | Notify | IM C3000, MP C3003 |
| `doNotify#81` | hidden |  | IM C3000, MP C3003 |
| `doNotify#9` | checkbox | Notify |  |
| `groupName` | hidden |  |  |
| `sharedBody` | text |  | IM C3000, MP C3003 |

Labels shown: Address List / Address List; Groups to Notify / Address List; Groups to Notify / Group 1; Groups to Notify / Group 2; Groups to Notify / Group 3; Groups to Notify / Group 4; Items to Notify / Call Service; Items to Notify / Cover Open; Items to Notify / Detailed Settings of Each Item; Items to Notify / Device Access Violation; Items to Notify / File Storage Memory Full Soon; Items to Notify / Out of Paper: Tray 1; Items to Notify / Out of Paper: Tray 2; Items to Notify / Out of Toner; Items to Notify / Output Tray Full; Items to Notify / Paper Misfeed; Items to Notify / Paper Tray Error; Items to Notify / Replacement Required Soon: Unit; Items to Notify / Replacement Required: Unit; Items to Notify / Toner Almost Empty; Items to Notify / Toner Almost Empty (Remaining Level Selectable); Items to Notify / Unit Connection Error; Items to Notify / Waste Toner Bottle is Almost Full; Items to Notify / Waste Toner Bottle is Full; Notification Message; Select Groups/Items to Notify / Add Staples; Select Groups/Items to Notify / Almost Out of Paper; Select Groups/Items to Notify / Call Service; Select Groups/Items to Notify / Cover Open; Select Groups/Items to Notify / Detailed Settings of Each Item; Select Groups/Items to Notify / Device Access Violation; Select Groups/Items to Notify / Duplex Unit Error; Select Groups/Items to Notify / File Storage Memory Full Soon; Select Groups/Items to Notify / Group-1; Select Groups/Items to Notify / Hole Punch Receptacle is Full; Select Groups/Items to Notify / Out of Paper; Select Groups/Items to Notify / Out of Toner; Select Groups/Items to Notify / Output Tray Full; Select Groups/Items to Notify / Paper Misfeed; Select Groups/Items to Notify / Paper Tray Error; Select Groups/Items to Notify / Replacement Required Soon: Fuser Unit; Select Groups/Items to Notify / Replacement Required Soon: Fusing Unit; Select Groups/Items to Notify / Replacement Required: Fuser Unit; Select Groups/Items to Notify / Replacement Required: Fusing Unit; Select Groups/Items to Notify / Time to refill staples soon; Select Groups/Items to Notify / Toner Almost Empty; Select Groups/Items to Notify / Toner Almost Empty (Remaining Level Selectable); Select Groups/Items to Notify / Unit Connection Error; Select Groups/Items to Notify / Waste Toner Bottle is Almost Full; Select Groups/Items to Notify / Waste Toner Bottle is Full


### `websys/config/getEmailRequestConfig.cgi` – On-demand Email Notification

Models: IM C3000, MP C3003 · saves to: `setEmailRequestConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `accessRestriction` | hidden |  |  |
| `accessRestriction#2` | hidden |  |  |
| `accessRestriction#3` | hidden |  |  |
| `accessRestriction#4` | hidden |  |  |
| `accessRestriction#5` | hidden |  |  |
| `accessRestriction#6` | hidden |  |  |
| `accessRestriction1` | hidden |  |  |
| `accessRestriction1#2` | hidden |  |  |
| `accessRestriction2` | hidden |  |  |
| `accessRestriction2#2` | hidden |  |  |
| `accessRestriction3` | hidden |  |  |
| `accessRestriction3#2` | hidden |  |  |
| `accessRestriction4` | hidden |  |  |
| `accessRestriction4#2` | hidden |  |  |
| `accessRestriction5` | hidden |  |  |
| `accessRestriction5#2` | hidden |  |  |
| `accessRestriction6` | radio | Active, Inactive |  |
| `commonNotifyComment` | text |  |  |
| `mailLang` | select | English |  |
| `mailLang#2` | select | English |  |
| `mailLang#3` | select | English |  |
| `mailSubjectAddInfo` | text |  |  |
| `receivableMailAddress` | text |  |  |
| `receivableMailAddress#2` | text |  |  |
| `receivableMailAddress#3` | text |  |  |

Labels shown: Access Restriction to Information / Active Inactive; Notification Message; Notification Subject; Receivable Email Address/Domain Name Settings / 1; Receivable Email Address/Domain Name Settings / 2; Receivable Email Address/Domain Name Settings / 3; Receivable Email Address/Domain Name Settings / Receivable Email Address/Domain Name


### `websys/config/getForceStampSetting.cgi` – Compulsory Security Stamp

Models: IM C3000, MP C3003 · saves to: `setForceStampSetting.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `cpyLocationAdjust_X` | text |  |  |
| `cpyLocationAdjust_Y` | text |  |  |
| `cpyLocationList` | select | Bottom Left, Bottom Right, Top Left, Top Right |  |
| `docBoxLocationAdjust_X` | text |  |  |
| `docBoxLocationAdjust_Y` | text |  |  |
| `docBoxLocationList` | select | Bottom Left, Bottom Right, Top Left, Top Right |  |
| `enableCpyForceStampSetting` | radio | Off, On |  |
| `enableCpyIPAddr` | radio | Do not Stamp, Stamp |  |
| `enableCpyOutputInfo` | radio | Do not Stamp, Stamp Login User Name, Stamp User Name |  |
| `enableCpyOutputInfoUser` | hidden |  |  |
| `enableCpySerialNo` | radio | Do not Stamp, Stamp |  |
| `enableCpyTimer` | radio | Do not Stamp, Stamp |  |
| `enableDocBoxForceStampSetting` | radio | Off, On |  |
| `enableDocBoxIPAddr` | radio | Do not Stamp, Stamp |  |
| `enableDocBoxOutputInfo` | radio | Do not Stamp, Stamp Login User Name, Stamp User Name |  |
| `enableDocBoxOutputInfoUser` | hidden |  |  |
| `enableDocBoxSerialNo` | radio | Do not Stamp, Stamp |  |
| `enableDocBoxTimer` | radio | Do not Stamp, Stamp |  |
| `enableFaxOutputInfoUser` | hidden |  |  |
| `enablePrtForceStampSetting` | radio | Off, On |  |
| `enablePrtIPAddr` | radio | Do not Stamp, Stamp |  |
| `enablePrtOutputInfo` | radio | Do not Stamp, Stamp Login User Name, Stamp User Name |  |
| `enablePrtOutputInfoUser` | hidden |  |  |
| `enablePrtSerialNo` | radio | Do not Stamp, Stamp |  |
| `enablePrtTimer` | radio | Do not Stamp, Stamp |  |
| `prtLocationAdjust_X` | text |  |  |
| `prtLocationAdjust_Y` | text |  |  |
| `prtLocationList` | select | Bottom Left, Bottom Right, Top Left, Top Right |  |

Labels shown: Adjust Stamp Position / Adjust Position; Adjust Stamp Position / Stamp Position; Copier / Compulsory Security Stamp; Copier / Date/Time; Copier / Machine ID; Copier / Machine IP Address; Copier / Printout User Name; Document Server / Compulsory Security Stamp; Document Server / Date/Time; Document Server / Machine ID; Document Server / Machine IP Address; Document Server / Printout User Name; Printer / Compulsory Security Stamp; Printer / Date/Time; Printer / Machine ID; Printer / Machine IP Address; Printer / Printout User Name


### `websys/config/getInquiryInfo.cgi` – Inquiry

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setInquiryInfo.cgi`


### `websys/config/getLimitCountConfig.cgi` – Print Volume Use Limitation

Models: IM C3000, MP C3003, SP C360SNw · saves to: `getLimitCountAutoResetDay.cgi, setLimitCountConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `limitCountAutoResetDayTerm` | text |  | IM C3000 |
| `limitCountAutoResetMonthTermDay` | text |  | IM C3000 |
| `limitCountAutoResetNextDay_hour` | hidden |  | IM C3000 |
| `limitCountAutoResetNextDay_min` | hidden |  | IM C3000 |
| `limitCountAutoResetOnceDay` | hidden |  | IM C3000 |
| `limitCountAutoResetOnceDay_day` | text |  | IM C3000 |
| `limitCountAutoResetOnceDay_month` | text |  | IM C3000 |
| `limitCountAutoResetOnceDay_year` | text |  | IM C3000 |
| `limitCountAutoResetOnceTime` | hidden |  | IM C3000 |
| `limitCountAutoResetOnceTime_hour` | text |  | IM C3000 |
| `limitCountAutoResetOnceTime_min` | text |  | IM C3000 |
| `limitCountAutoResetSetting` | select | Every Month, Off, Specify Cycle, Specify Date | IM C3000 |
| `limitCountCpyColorLarge` | text |  | IM C3000 |
| `limitCountCpyColorSmall` | text |  | IM C3000 |
| `limitCountCpyMonoLarge` | text |  | IM C3000 |
| `limitCountCpyMonoSmall` | text |  | IM C3000 |
| `limitCountPrnColorLarge` | text |  | IM C3000 |
| `limitCountPrnColorSmall` | text |  | IM C3000 |
| `limitCountPrnMonoLarge` | text |  | IM C3000 |
| `limitCountPrnMonoSmall` | text |  | IM C3000 |
| `limitCountUnitSelection` | select | Allow Continue Use, Finish Job and Limit, Stop Job | IM C3000 |

Labels shown: Copier / Black & White: A3/DLT; Copier / Black & White: Others; Copier / Color: A3/DLT; Copier / Color: Others; Machine Action When Limit is Reached / Machine Action When Limit is Reached; Printer / Black & White: A3/DLT; Printer / Black & White: Others; Printer / Color: A3/DLT; Printer / Color: Others; Volume Use Counter: Scheduled/Specified Reset Settings / Cycle (Day); Volume Use Counter: Scheduled/Specified Reset Settings / Next Reset Date; Volume Use Counter: Scheduled/Specified Reset Settings / Reset Date; Volume Use Counter: Scheduled/Specified Reset Settings / Reset Time; Volume Use Counter: Scheduled/Specified Reset Settings / Specified Reset Date; Volume Use Counter: Scheduled/Specified Reset Settings / Volume Use Counter: Scheduled/Specified Reset Settings


### `websys/config/getLogConfig.cgi` – Logs

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setLogConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `LOG_ACC_ADDR_BACKUP` | radio |  |  |
| `LOG_ACC_ADDR_RESTORE` | radio |  |  |
| `LOG_ACC_CERT_LOGIN` | radio |  |  |
| `LOG_ACC_CERT_LOGOUT` | radio |  |  |
| `LOG_ACC_CERT_USER_LOCK_OUT` | radio |  |  |
| `LOG_ACC_CNFIG_CONFIGURATION` | radio |  |  |
| `LOG_ACC_COM_ACCESS_ATTACK` | radio |  |  |
| `LOG_ACC_DOC_ALL_DELETE` | radio |  | IM C3000, MP C3003 |
| `LOG_ACC_DOC_CREATE` | radio |  | IM C3000, MP C3003 |
| `LOG_ACC_DOC_DELETE` | radio |  | IM C3000, MP C3003 |
| `LOG_ACC_DOC_EDIT` | radio |  | IM C3000 |
| `LOG_ACC_DOC_FOLDER_HANDLE` | radio |  | IM C3000, MP C3003 |
| `LOG_ACC_DOC_INSERTION` | radio |  | IM C3000 |
| `LOG_ACC_FAIR_CHECK` | radio |  | IM C3000, MP C3003 |
| `LOG_ACC_FAIR_FIRMWARE_UPDATE` | radio |  |  |
| `LOG_ACC_FAIR_KEY_OPERATION` | radio |  |  |
| `LOG_ACC_FAIR_MODULE_CHANGE` | radio |  | IM C3000, MP C3003 |
| `LOG_ACC_FAIR_MODULE_COMPO` | radio |  |  |
| `LOG_ACC_SYS_CNT_CLEAR_ALLUSER` | radio |  |  |
| `LOG_ACC_SYS_CNT_CLEAR_ONEUSER` | radio |  |  |
| `LOG_ACC_SYS_IMAGE_INVALID` | radio |  |  |
| `LOG_ACC_SYS_LOG_TRANSFER` | radio |  |  |
| `LOG_ACC_SYS_PREFS_EXPORT` | radio |  |  |
| `LOG_ACC_SYS_PREFS_INPORT` | radio |  |  |
| `LOG_ACC_SYS_SDK_TRACKING` | radio |  |  |
| `LOG_COM_ACCESS` | radio |  |  |
| `LOG_DBOX_STORAGE` | radio |  | IM C3000, MP C3003 |
| `LOG_DBOX_STORAGE_NETWORK` | radio |  | MP C3003 |
| `LOG_ECO_JOB_INFO` | radio |  |  |
| `LOG_ECO_PAPER_CONSUMPTION` | radio |  |  |
| `LOG_ECO_POWER_CHANGE` | radio |  |  |
| `LOG_ECO_POWER_CONSUMPTION` | radio |  | IM C3000, MP C3003 |
| `LOG_ECO_POWER_OFF` | radio |  |  |
| `LOG_ECO_POWER_ON` | radio |  |  |
| `LOG_FAX_SEND` | radio |  | MP C3003 |
| `LOG_PRT_KEEP` | radio |  | IM C3000, MP C3003 |
| `LOG_PRT_PAUSE` | radio |  | IM C3000, MP C3003 |
| `LOG_PRT_SECURE` | radio |  |  |
| `LOG_PRT_STORAGE` | radio |  | IM C3000, MP C3003 |
| `LOG_SCAN_DELIVERY` | radio |  |  |
| `LOG_SCAN_DELIVERY_DOC` | radio |  | IM C3000, MP C3003 |
| `LOG_SCAN_DELIVERY_STORAGE` | radio |  | IM C3000, MP C3003 |
| `LOG_SCAN_GET_DOC` | radio |  | IM C3000, MP C3003 |
| `LOG_SCAN_LINK_DELIVERY_DOC` | radio |  | MP C3003 |
| `LOG_SCAN_LINK_DELIVERY_STORAGE` | radio |  | MP C3003 |
| `LOG_SCAN_STORAGE` | radio |  |  |
| `LOG_SCAN_TWAIN` | radio |  |  |
| `RESOURCE_ID84` | radio |  |  |
| `RESOURCE_ID86` | radio |  | IM C3000, MP C3003 |
| `RESOURCE_ID87` | radio |  |  |
| `RESOURCE_ID88` | radio |  |  |
| `RESOURCE_ID89` | radio |  |  |
| `accessConf` | hidden |  |  |
| `accessLogEnable` | radio |  |  |
| `accessLogSelectedLevel` | select |  |  |
| `billingCodeRecord` | radio |  |  |
| `deleteConfirmed` | hidden |  |  |
| `ecologyLogEnable` | radio |  |  |
| `ecologyLogSelectedLevel` | select |  |  |
| `encryptModeAvailable` | hidden |  | MP C3003 |
| `encryptModeEnable` | radio |  | MP C3003 |
| `jobLogEnable` | radio |  |  |
| `jobLogSelectedLevel` | select |  |  |
| `logTransAvailable` | hidden |  |  |
| `logTransEnable` | hidden |  |  |
| `nfaAvailable` | hidden |  |  |
| `rwInfo` | hidden |  |  |
| `userOperation` | hidden |  |  |


### `websys/config/getMCertificateTop.cgi` – Device Certificate

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setApplicationCert.cgi, setMCertificateTop.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `applicationTarget` | hidden |  |  |
| `applicationTarget#2` | hidden |  | IM C3000, MP C3003 |
| `applicationTarget#3` | hidden |  | IM C3000, MP C3003 |
| `applicationTarget#4` | hidden |  | IM C3000, MP C3003 |
| `applicationTarget#5` | hidden |  | IM C3000, MP C3003 |
| `certificateOperation` | hidden |  |  |
| `operationTarget` | radio | 1, 2, 3, 4, 5, 6, 7, Certificate1, Certificate2, Certificate3, Certificate4, Certificate5, Certificate6 |  |
| `operationTarget#2` | select | Certificate1, Certificate2, Certificate3, Certificate4, Certificate5, Certificate6, Do not Use | IM C3000, MP C3003 |
| `operationTarget#3` | select | Certificate1, Certificate2, Certificate3, Certificate4, Certificate5, Certificate6 | IM C3000, MP C3003 |
| `operationTarget#4` | select | Certificate1, Certificate2, Certificate3, Certificate4, Certificate5, Certificate6 | IM C3000, MP C3003 |
| `operationTarget#5` | select | Certificate1, Certificate2, Certificate3, Certificate4, Certificate5, Certificate6, Do not Use | IM C3000, MP C3003 |
| `pcDay` | hidden |  |  |
| `pcMonth` | hidden |  |  |
| `pcYear` | hidden |  |  |

Labels shown: Certificate1; Certificate2; Certificate3; Certificate4; Certificate5; Certificate6; Certificate7; Certification / Application; Certification / DSM; Certification / Explanation; Certification / IEEE 802.1X; Certification / IPsec; Certification / PDF Digital Signature; Certification / PDF/A Digital Signature; Certification / S/MIME; Certification / SSL/TLS; Create; Explanation; Selection


### `websys/config/getNetworkSecurity.cgi` – Network Security

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setNetworkSecurity.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `$value/item[position()=$RSA]` | hidden |  | IM C3000 |
| `$value/item[position()=$SHA1]` | hidden |  | IM C3000 |
| `accessConf` | hidden |  |  |
| `digestAuth` | radio | Active, Inactive | IM C3000 |
| `diprint_ipv4` | radio | Active, Inactive |  |
| `diprint_ipv6` | radio | Active, Inactive |  |
| `driverPasswordEncrypt` | select | AES, DES, Simple Encryption | IM C3000, MP C3003 |
| `ftp_ipv4` | radio | Active, Inactive |  |
| `ftp_ipv6` | radio | Active, Inactive |  |
| `hpp_ipv4` | radio | Active, Inactive | IM C3000, MP C3003 |
| `hpp_ipv6` | radio | Active, Inactive | IM C3000, MP C3003 |
| `http_ipv4` | radio | Close, Open |  |
| `http_ipv6` | radio | Close, Open |  |
| `ippHttp_ipv4` | radio | Close, Open |  |
| `ippHttp_ipv6` | radio | Close, Open |  |
| `ipp_ipv4` | radio | Close, Open |  |
| `ipp_ipv6` | radio | Close, Open |  |
| `kerbEncrypt` | checkbox | AES256-CTS-HMAC-SHA1-96 |  |
| `kerbEncrypt#2` | checkbox | AES128-CTS-HMAC-SHA1-96 |  |
| `kerbEncrypt#3` | checkbox | DES3-CBC-SHA1 |  |
| `kerbEncrypt#4` | checkbox | RC4-HMAC |  |
| `kerbEncrypt#5` | checkbox | DES-CBC-MD5 |  |
| `kerberosEncrypt` | hidden |  |  |
| `keyExchange` | radio | Active, Inactive | IM C3000 |
| `lpr_ipv4` | radio | Active, Inactive |  |
| `lpr_ipv6` | radio | Active, Inactive |  |
| `nbt` | radio | Active, Inactive |  |
| `nrs` | radio | Active, Inactive | IM C3000 |
| `rendezvous_ipv4` | radio | Active, Inactive |  |
| `rendezvous_ipv6` | radio | Active, Inactive |  |
| `rfu_ipv4` | radio | Active, Inactive | IM C3000 |
| `rfu_ipv6` | radio | Active, Inactive | IM C3000 |
| `rsh_ipv4` | radio | Active, Inactive |  |
| `rsh_ipv6` | radio | Active, Inactive |  |
| `secLevel` | select | FIPS 140, Level 0, Level 1, Level 2, User Settings |  |
| `sftp_ipv4` | radio | Active, Inactive | MP C3003 |
| `sftp_ipv6` | radio | Active, Inactive | MP C3003 |
| `smb` | radio | Active, Inactive | IM C3000, MP C3003 |
| `smimeAlgorithm` | select | 3DES-168 bit, AES-128 bit, AES-256 bit, DES-56 bit, RC2-128 bit, RC2-40 bit, RC2-64 bit | IM C3000, MP C3003 |
| `smimeDigest` | select | MD5, SHA-256 bit, SHA-384 bit, SHA-512 bit, SHA1 | IM C3000, MP C3003 |
| `snmp` | radio | Active, Inactive |  |
| `snmpPriv` | radio | Encryption Only, Encryption/Cleartext |  |
| `snmpRemoteset` | radio | Off, On |  |
| `snmpV1V2` | radio | Active, Inactive |  |
| `snmpV3` | radio | Active, Inactive |  |
| `snmpv3Auth` | select | MD5, SHA1 |  |
| `snmpv3Encrypt` | select | AES-128, DES |  |
| `ssdp` | radio | Active, Inactive | IM C3000, MP C3003 |
| `ssh` | radio | Active, Inactive | MP C3003 |
| `sshEncrypt` | checkbox | DES | MP C3003 |
| `sshEncrypt#2` | checkbox | 3DES | MP C3003 |
| `sshEncrypt#3` | checkbox | AES-128 | MP C3003 |
| `sshEncrypt#4` | checkbox | AES-192 | MP C3003 |
| `sshEncrypt#5` | checkbox | AES-256 | MP C3003 |
| `sshEncrypt#6` | checkbox | Blowfish | MP C3003 |
| `sshEncrypt#7` | checkbox | Arcfour | MP C3003 |
| `sshSftpEncrypt` | hidden |  | MP C3003 |
| `ssl3Status` | radio | Active, Inactive |  |
| `sslEncryptMode` | select | Ciphertext Only, Ciphertext Priority, Ciphertext/Cleartext |  |
| `sslEncryptSettingStatus_3DES_168` | checkbox | 168bit |  |
| `sslEncryptSettingStatus_AES_128` | checkbox | 128bit |  |
| `sslEncryptSettingStatus_AES_256` | checkbox | 256bit |  |
| `sslEncryptSettingStatus_RC4_128` | checkbox | 128bit |  |
| `ssl_ipv4` | radio | Close, Open |  |
| `ssl_ipv6` | radio | Close, Open |  |
| `tcp_ipv6` | radio | Active, Inactive |  |
| `telnet_ipv4` | radio | Active, Inactive |  |
| `telnet_ipv6` | radio | Active, Inactive |  |
| `tls11Status` | radio | Active, Inactive |  |
| `tls12Status` | radio | Active, Inactive |  |
| `tlsStatus` | radio | Active, Inactive |  |
| `tmpAES_128` | hidden |  |  |
| `tmpAES_256` | hidden |  |  |
| `tmpDES3_168` | hidden |  |  |
| `tmpDiprint_ipv4` | hidden |  |  |
| `tmpDiprint_ipv6` | hidden |  |  |
| `tmpDrvPwdEncrypt` | hidden |  | IM C3000, MP C3003 |
| `tmpFtp_ipv4` | hidden |  |  |
| `tmpFtp_ipv6` | hidden |  |  |
| `tmpHpp_ipv4` | hidden |  | IM C3000, MP C3003 |
| `tmpHpp_ipv6` | hidden |  | IM C3000, MP C3003 |
| `tmpHttp_ipv4` | hidden |  |  |
| `tmpHttp_ipv6` | hidden |  |  |
| `tmpIppHttp_ipv4` | hidden |  |  |
| `tmpIppHttp_ipv6` | hidden |  |  |
| `tmpIpp_ipv4` | hidden |  |  |
| `tmpIpp_ipv6` | hidden |  |  |
| `tmpKerberosEncrypt` | hidden |  |  |
| `tmpLpr_ipv4` | hidden |  |  |
| `tmpLpr_ipv6` | hidden |  |  |
| `tmpNbt` | hidden |  |  |
| `tmpNrs` | hidden |  | IM C3000 |
| `tmpRC4_128` | hidden |  |  |
| `tmpRendezvous_ipv4` | hidden |  |  |
| `tmpRendezvous_ipv6` | hidden |  |  |
| `tmpRfu_ipv4` | hidden |  | IM C3000 |
| `tmpRfu_ipv6` | hidden |  | IM C3000 |
| `tmpRsh_ipv4` | hidden |  |  |
| `tmpRsh_ipv6` | hidden |  |  |
| `tmpSftp_ipv4` | hidden |  | MP C3003 |
| `tmpSftp_ipv6` | hidden |  | MP C3003 |
| `tmpSmb` | hidden |  | IM C3000, MP C3003 |
| `tmpSmimeAlgorithm` | hidden |  | IM C3000, MP C3003 |
| `tmpSmimeDigest` | hidden |  | IM C3000, MP C3003 |
| `tmpSnmp` | hidden |  |  |
| `tmpSnmpPriv` | hidden |  |  |
| `tmpSnmpRemoteset` | hidden |  |  |
| `tmpSnmpV1V2` | hidden |  |  |
| `tmpSnmpV3` | hidden |  |  |
| `tmpSnmpv3Auth` | hidden |  |  |
| `tmpSnmpv3Encrypt` | hidden |  |  |
| `tmpSsdp` | hidden |  | IM C3000, MP C3003 |
| `tmpSsh` | hidden |  | MP C3003 |
| `tmpSshSftpEncrypt` | hidden |  | MP C3003 |
| `tmpSsl3` | hidden |  | IM C3000 |
| `tmpSsl_ipv4` | hidden |  |  |
| `tmpSsl_ipv6` | hidden |  |  |
| `tmpTSsl3` | hidden |  | MP C3003, SP C360SNw |
| `tmpTcp_ipv4` | hidden |  |  |
| `tmpTcp_ipv6` | hidden |  |  |
| `tmpTelnet_ipv4` | hidden |  |  |
| `tmpTelnet_ipv6` | hidden |  |  |
| `tmpTls` | hidden |  |  |
| `tmpTls11` | hidden |  |  |
| `tmpTls12` | hidden |  |  |
| `tmpWsDevice_ipv4` | hidden |  |  |
| `tmpWsDevice_ipv6` | hidden |  |  |
| `tmpWsEncrypt` | hidden |  |  |
| `tmpWsPrinter` | hidden |  |  |
| `tmpWsScanner` | hidden |  | IM C3000, MP C3003 |
| `wsDevice_ipv4` | radio | Active, Inactive |  |
| `wsDevice_ipv6` | radio | Active, Inactive |  |
| `wsEncrypt` | radio | Active, Inactive |  |
| `wsPrinter` | radio | Active, Inactive |  |
| `wsScanner` | radio | Active, Inactive | IM C3000, MP C3003 |

Labels shown: Driver Encryption Key / Encryption Strength; Kerberos Authentication / DES3-CBC-SHA1; Kerberos Authentication / Encryption Algorithm; S/MIME / Digest Algorithm; S/MIME / Encryption Algorithm; SNMP / Permit SNMPv3 Communication; SNMP / Permit Settings by SNMPv1 and v2; SNMP / SNMP; SNMP / SNMPv1,v2 Function; SNMP / SNMPv3 Function; SNMPv3 / Authentication Algorithm; SNMPv3 / Encryption Algorithm; SSL/TLS Version / 3DES; SSL/TLS Version / @Remote Service; SSL/TLS Version / Bonjour; SSL/TLS Version / DIGEST; SSL/TLS Version / DIPRINT; SSL/TLS Version / Encryption Strength Setting; SSL/TLS Version / FTP; SSL/TLS Version / Firmware Update; SSL/TLS Version / KEY EXCHANGE; SSL/TLS Version / LPR; SSL/TLS Version / NetBIOS over TCP/IPv4; SSL/TLS Version / RC4; SSL/TLS Version / RHPP; SSL/TLS Version / RSH/RCP; SSL/TLS Version / SMB; SSL/TLS Version / SSDP; SSL/TLS Version / SSL3.0; SSL/TLS Version / TELNET; SSL/TLS Version / TLS1.0; SSL/TLS Version / TLS1.1; SSL/TLS Version / TLS1.2; SSL/TLS Version / WSD (Device); SSL/TLS Version / WSD (Encrypted Communication of Device); SSL/TLS Version / WSD (Printer); SSL/TLS Version / WSD (Scanner); Security Level; TCP/IP / 3DES; TCP/IP / Bonjour; TCP/IP / Certificate Status; TCP/IP / DIPRINT; TCP/IP / Encryption Strength Setting; TCP/IP / FTP; TCP/IP / HTTP; TCP/IP / IPP; TCP/IP / IPv4; TCP/IP / LPR; TCP/IP / NetBIOS over TCP/IPv4; TCP/IP / Permit SSL/TLS Communication; TCP/IP / Port 631; TCP/IP / RC4; TCP/IP / RHPP; TCP/IP / RSH/RCP; TCP/IP / SMB; TCP/IP / SSDP; TCP/IP / SSL/TLS; TCP/IP / SSL/TLS Version; TCP/IP / SSL3.0; TCP/IP / TCP/IP …


### `websys/config/getPaperConfig.cgi` – Paper

Models: MP C3003, SP C360SNw · saves to: `setPaperConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `abIsAutoTraySelection` | hidden |  |  |
| `abIsAutoTraySelection#2` | hidden |  |  |
| `abIsAutoTraySelection#3` | hidden |  | MP C3003 |
| `abIsAutoTraySelection#4` | hidden |  | MP C3003 |
| `abIsAutoTraySelection#5` | hidden |  | MP C3003 |
| `accessConf` | hidden |  |  |
| `aiTrayId` | hidden |  |  |
| `aiTrayId#2` | hidden |  |  |
| `aiTrayId#3` | hidden |  | MP C3003 |
| `aiTrayId#4` | hidden |  | MP C3003 |
| `aiTrayId#5` | hidden |  | MP C3003 |
| `aiUserPaperRef` | hidden |  |  |
| `aiUserPaperRef#2` | hidden |  |  |
| `aiUserPaperRef#3` | hidden |  | MP C3003 |
| `aiUserPaperRef#4` | hidden |  | MP C3003 |
| `aiUserPaperRef#5` | hidden |  | MP C3003 |
| `aszDuplexPrintType` | hidden |  |  |
| `aszDuplexPrintType#2` | hidden |  |  |
| `aszDuplexPrintType#3` | hidden |  | MP C3003 |
| `aszDuplexPrintType#4` | hidden |  | MP C3003 |
| `aszDuplexPrintType#5` | hidden |  | MP C3003 |
| `aszFreeSizeL` | hidden |  |  |
| `aszFreeSizeL#2` | hidden |  |  |
| `aszFreeSizeL#3` | hidden |  | MP C3003 |
| `aszFreeSizeL#4` | hidden |  | MP C3003 |
| `aszFreeSizeL#5` | hidden |  | MP C3003 |
| `aszFreeSizeUnit` | hidden |  |  |
| `aszFreeSizeUnit#2` | hidden |  |  |
| `aszFreeSizeUnit#3` | hidden |  | MP C3003 |
| `aszFreeSizeUnit#4` | hidden |  | MP C3003 |
| `aszFreeSizeUnit#5` | hidden |  | MP C3003 |
| `aszFreeSizeW` | hidden |  |  |
| `aszFreeSizeW#2` | hidden |  |  |
| `aszFreeSizeW#3` | hidden |  | MP C3003 |
| `aszFreeSizeW#4` | hidden |  | MP C3003 |
| `aszFreeSizeW#5` | hidden |  | MP C3003 |
| `aszInputTraySetting` | hidden |  |  |
| `aszInputTraySetting#2` | hidden |  |  |
| `aszInputTraySetting#3` | hidden |  | MP C3003 |
| `aszInputTraySetting#4` | hidden |  | MP C3003 |
| `aszInputTraySetting#5` | hidden |  | MP C3003 |
| `aszPaperCustomType` | hidden |  |  |
| `aszPaperCustomType#2` | hidden |  |  |
| `aszPaperCustomType#3` | hidden |  | MP C3003 |
| `aszPaperCustomType#4` | hidden |  | MP C3003 |
| `aszPaperCustomType#5` | hidden |  | MP C3003 |
| `aszPaperSize` | hidden |  |  |
| `aszPaperSize#2` | hidden |  |  |
| `aszPaperSize#3` | hidden |  | MP C3003 |
| `aszPaperSize#4` | hidden |  | MP C3003 |
| `aszPaperSize#5` | hidden |  | MP C3003 |
| `aszPaperThick` | hidden |  |  |
| `aszPaperThick#2` | hidden |  |  |
| `aszPaperThick#3` | hidden |  | MP C3003 |
| `aszPaperThick#4` | hidden |  | MP C3003 |
| `aszPaperThick#5` | hidden |  | MP C3003 |
| `aszPaperType` | hidden |  |  |
| `aszPaperType#2` | hidden |  |  |
| `aszPaperType#3` | hidden |  | MP C3003 |
| `aszPaperType#4` | hidden |  | MP C3003 |
| `aszPaperType#5` | hidden |  | MP C3003 |
| `confirmExec` | hidden |  |  |
| `confirmExec#2` | hidden |  |  |
| `confirmExec#3` | hidden |  | MP C3003 |
| `confirmExec#4` | hidden |  | MP C3003 |
| `confirmExec#5` | hidden |  | MP C3003 |
| `isDomDestination` | hidden |  |  |
| `isLctAlaska` | hidden |  | MP C3003 |
| `isLctMalay` | hidden |  | MP C3003 |
| `isProMachine` | hidden |  | MP C3003 |
| `isSuperiorConnect` | hidden |  |  |
| `lctType` | hidden |  | SP C360SNw |
| `local_abIsAutoTraySelection` | select | Off, On |  |
| `local_abIsAutoTraySelection#2` | select | Off, On |  |
| `local_abIsAutoTraySelection#3` | select | Off, On | MP C3003 |
| `local_abIsAutoTraySelection#4` | select | Off, On | MP C3003 |
| `local_abIsAutoTraySelection#5` | select | Off, On | MP C3003 |
| `local_aszDuplexPrintType` | select | Off, On |  |
| `local_aszDuplexPrintType#2` | select | Off, On |  |
| `local_aszDuplexPrintType#3` | select | Off, On | MP C3003 |
| `local_aszDuplexPrintType#4` | select | Off, On | MP C3003 |
| `local_aszDuplexPrintType#5` | select | Off, On | MP C3003 |
| `local_aszFreeSizeL` | hidden |  |  |
| `local_aszFreeSizeL#2` | text |  |  |
| `local_aszFreeSizeL#3` | text |  | MP C3003 |
| `local_aszFreeSizeL#4` | text |  | MP C3003 |
| `local_aszFreeSizeL#5` | text |  | MP C3003 |
| `local_aszFreeSizeW` | hidden |  |  |
| `local_aszFreeSizeW#2` | text |  |  |
| `local_aszFreeSizeW#3` | text |  | MP C3003 |
| `local_aszFreeSizeW#4` | text |  | MP C3003 |
| `local_aszFreeSizeW#5` | text |  | MP C3003 |
| `local_aszPaperCustomType` | hidden |  |  |
| `local_aszPaperCustomType#2` | hidden |  |  |
| `local_aszPaperCustomType#3` | hidden |  | MP C3003 |
| `local_aszPaperCustomType#4` | hidden |  | MP C3003 |
| `local_aszPaperCustomType#5` | hidden |  | MP C3003 |
| `local_aszPaperSize` | hidden | 16K Portrait, 3 7/8 x 7 1/2 Portrait, 4 1/8 x 9 1/2 Portrait, 7 1/4 x 10 1/2 Portrait, 8 1/2 x 12 Portrait, 8 1/2 x 13 2/5 Portrait, 8 1/2 x 13 Portrait, 8 1/4 x 13 Portrait, 8 1/4 x 14 Portrait, 8 x  |  |
| `local_aszPaperSize#2` | select |  |  |
| `local_aszPaperSize#3` | select |  | MP C3003 |
| `local_aszPaperSize#4` | select |  | MP C3003 |
| `local_aszPaperSize#5` | select |  | MP C3003 |
| `local_aszPaperThick` | select | Middle Thick Paper (82 to 105g/m²), Middle Thick Paper (91 to 128g/m²), Plain Paper (60 to 81g/m²), Plain Paper 1 (66 to 74g/m²), Plain Paper 2 (75 to 90g/m²), Thick Paper 1 (106 to 169g/m²), Thick Pa |  |
| `local_aszPaperThick#2` | select | Middle Thick Paper (82 to 105g/m²), Middle Thick Paper (91 to 128g/m²), Plain Paper (60 to 81g/m²), Plain Paper 1 (66 to 74g/m²), Plain Paper 2 (75 to 90g/m²), Thick Paper 1 (106 to 169g/m²), Thick Pa |  |
| `local_aszPaperThick#3` | select | Middle Thick Paper (82 to 105g/m²), Plain Paper (60 to 81g/m²), Thick Paper 1 (106 to 169g/m²), Thick Paper 2 (170 to 220g/m²), Thick Paper 3 (221 to 256g/m²), Thick Paper 4 (257 to 300g/m²), Thin Pap | MP C3003 |
| `local_aszPaperThick#4` | select | Middle Thick Paper (82 to 105g/m²), Plain Paper (60 to 81g/m²), Thick Paper 1 (106 to 169g/m²), Thick Paper 2 (170 to 220g/m²), Thick Paper 3 (221 to 256g/m²), Thick Paper 4 (257 to 300g/m²), Thin Pap | MP C3003 |
| `local_aszPaperThick#5` | select | Middle Thick Paper (82 to 105g/m²), Plain Paper (60 to 81g/m²), Thick Paper 1 (106 to 169g/m²), Thick Paper 2 (170 to 220g/m²), Thick Paper 3 (221 to 256g/m²), Thick Paper 4 (257 to 300g/m²), Thin Pap | MP C3003 |
| `local_aszPaperType` | select | Bond Paper, Cardstock, Coated Paper, Coated Paper: Gloss Print, Color Paper, Envelope, Label Paper, Letterhead, Plain Paper, Preprinted Paper, Recycled Paper, Special Paper 1, Special Paper 2, Special |  |
| `local_aszPaperType#2` | select | Bond Paper, Cardstock, Coated Paper, Coated Paper: Gloss Print, Color Paper, Envelope, Label Paper, Letterhead, Plain Paper, Preprinted Paper, Recycled Paper, Special Paper 1, Special Paper 2, Special |  |
| `local_aszPaperType#3` | select | Bond Paper, Cardstock, Coated Paper, Coated Paper: Gloss Print, Color Paper, Envelope, Letterhead, Plain Paper, Preprinted Paper, Recycled Paper, Special Paper 1, Special Paper 2, Special Paper 3 | MP C3003 |
| `local_aszPaperType#4` | select | Bond Paper, Cardstock, Coated Paper, Coated Paper: Gloss Print, Color Paper, Envelope, Letterhead, Plain Paper, Preprinted Paper, Recycled Paper, Special Paper 1, Special Paper 2, Special Paper 3 | MP C3003 |
| `local_aszPaperType#5` | select | Bond Paper, Cardstock, Coated Paper, Coated Paper: Gloss Print, Color Paper, Envelope, Label Paper, Letterhead, OHP (Transparency), Plain Paper, Preprinted Paper, Recycled Paper, Special Paper 1, Spec | MP C3003 |
| `machineName` | hidden |  |  |
| `thickInfo` | hidden |  |  |
| `thickInfo#2` | hidden |  |  |
| `thickInfo#3` | hidden |  | MP C3003 |
| `thickInfo#4` | hidden |  | MP C3003 |
| `thickInfo#5` | hidden |  | MP C3003 |
| `userPaperRef` | hidden |  |  |
| `userPaperRef#2` | hidden |  |  |
| `userPaperRef#3` | hidden |  | MP C3003 |
| `userPaperRef#4` | hidden |  | MP C3003 |
| `userPaperRef#5` | hidden |  | MP C3003 |
| `usrPaperNum` | hidden |  |  |

Labels shown: Bypass Tray / Paper Size; Custom Paper Size / (127.0 - 1260.0)mm; Custom Paper Size / (148.0 - 356.0)mm; Custom Paper Size / (148.0 - 457.2)mm; Custom Paper Size / (148.0 - 600.0)mm; Custom Paper Size / (182.0 - 320.0)mm; Custom Paper Size / (64.0 - 216.0)mm; Custom Paper Size / (82.5 - 216.0)mm; Custom Paper Size / (90.0 - 320.0)mm; Custom Paper Size / Paper Thickness; Custom Paper Size / Paper Type; Custom Paper Size / Paper Weight; The paper thickness will not be displayed on the Home screen when settings other than Plain Paper are selected. / Apply Auto Paper Select; The paper thickness will not be displayed on the Home screen when settings other than Plain Paper are selected. / Apply Duplex; The paper weight will not be displayed on the Home screen when settings other than Plain Paper are selected. / Apply Auto Paper Select; The paper weight will not be displayed on the Home screen when settings other than Plain Paper are selected. / Apply Duplex; Tray 1 / Paper Size(*); Tray 1 / Paper Thickness; Tray 1 / Paper Type; Tray 2 / Paper Size; Tray 3 / Paper Size; Tray 4 / Paper Size


### `websys/config/getPrtCopyPattern.cgi` – Unauthorized Copy Prevention: Printer

Models: IM C3000, MP C3003 · saves to: `setPrtCopyPattern.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `copyPattern` | radio | Off, On |  |
| `copyPatternAngle` | text |  |  |
| `copyPatternColor` | select | Black, Cyan, Magenta | IM C3000 |
| `copyPatternDensity` | select | 1 (Light), 1 (Lightest), 2 (Lighter), 3 (Nomal), 4 (Darker), 5 (Dark), 5 (Darkest) |  |
| `copyPatternEffectGuard` | select | Background Only, Text and Background |  |
| `copyPatternEffectPattern` | select | Background Only, Reverse Patterns (Text/Background), Text Only, Text and Background |  |
| `copyPatternFontPCL` | select | NimbusMono Bold, NimbusRoman Bold, NimbusSans Bold |  |
| `copyPatternFontPS` | select |  |  |
| `copyPatternFontSize` | text |  |  |
| `copyPatternLineSpace` | text |  |  |
| `copyPatternMask` | select | None, Type 1, Type 10, Type 2, Type 3, Type 4, Type 5, Type 6, Type 7, Type 8, Type 9 |  |
| `copyPatternPosition` | select | Bottom Center, Bottom Left, Bottom Right, Center, Top Center, Top Left, Top Right |  |
| `copyPatternPriority` | select | Driver/Command, Driver/Command (Most Settings), Machine Setting(s) |  |
| `copyPatternText` | select | Confidential, Confidential Document, Controlled Document, Copy Prohibited, Copy Restricted, Date & Time, Do not Specify, Do not copy, File Name, File Name + Date & Time, Illegal Copy, In Confidence, I |  |
| `copyPatternTextRepeat` | select | Off, On, On (Rotate 180 Degrees at Carriage Return) |  |
| `copyPatternTextUserDefined1` | text |  |  |
| `copyPatternTextUserDefined2` | text |  |  |
| `copyPatternType` | radio | Data Security for Copying, Unauthorized Copy Prevention for Pattern |  |

Labels shown: Compulsory Unauthorized Copy Prevention; Mask Type for Pattern/Density/Effect / Data Security for Copying Effect; Mask Type for Pattern/Density/Effect / Mask Type for Pattern; Mask Type for Pattern/Density/Effect / Pattern Density; Mask Type for Pattern/Density/Effect / RPCS Pattern Color; Mask Type for Pattern/Density/Effect / Unauthorized Copy Prevention of Patterns Result; Prevention Text Settings / Carriage Return Space; Prevention Text Settings / PCL Fonts for Texts; Prevention Text Settings / PS Fonts for Texts; Prevention Text Settings / Point Size; Prevention Text Settings / Repeat Text; Prevention Text Settings / Text Angle; Prevention Text Settings / Text Position; Prevention Text Settings / Text Selection; Prevention Text Settings / User Text 1; Prevention Text Settings / User Text 2; Unauthorized Copy Prevention Setting; Unauthorized Copy Prevention Type; [Note] When RPCS is used any entered values less than 90, 180 or 270 will be truncated, e.g. 60 will be set as 0, 130 as 90, 200 as 180 and so on. / Repeat Text; [Note] When RPCS is used any entered values less than 90, 180 or 270 will be truncated, e.g. 60 will be set as 0, 130 as 90, 200 as 180 and so on. / Text Position


### `websys/config/getRendezvousConfig.cgi` – Bonjour

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setRendezvousConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `computerName` | text |  |  |
| `enableProtocolIPv4` | radio | Active, Inactive |  |
| `enableProtocolIPv6` | radio | Active, Inactive |  |
| `location` | text |  |  |
| `priorityDIPRINT` | text |  |  |
| `priorityIPP` | text |  |  |
| `priorityLPR` | text |  |  |

Labels shown: Bonjour / Active Inactive; Ethernet + Wireless LAN / Computer Name; Ethernet + Wireless LAN / Local Hostname; Ethernet + Wireless LAN / Location; Ethernet / Computer Name; Ethernet / Local Hostname; Ethernet / Location; Lowest priority value = 99 / DIPRINT; Lowest priority value = 99 / IPP; Lowest priority value = 99 / LPR


### `websys/config/getSSLConfig.cgi` – SSL/TLS

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setSSLConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `SSL3Status` | radio | Active, Inactive |  |
| `SSLStatusV4` | radio | Active, Inactive |  |
| `SSLStatusV6` | radio | Active, Inactive |  |
| `TLS11Status` | radio | Active, Inactive |  |
| `TLS12Status` | radio | Active, Inactive |  |
| `TLSStatus` | radio | Active, Inactive |  |
| `accessConf` | hidden |  |  |
| `digestAuth` | radio | Active, Inactive | IM C3000 |
| `encryptMode` | select | Ciphertext Only, Ciphertext Priority, Ciphertext/Cleartext |  |
| `keyExchange` | radio | Active, Inactive | IM C3000 |
| `sslEncryptSettingStatus_3DES_168` | checkbox | 168bit |  |
| `sslEncryptSettingStatus_AES_128` | checkbox | 128bit |  |
| `sslEncryptSettingStatus_AES_256` | checkbox | 256bit |  |
| `sslEncryptSettingStatus_CHACHA20` | hidden |  | IM C3000 |
| `sslEncryptSettingStatus_CHACHA20box` | hidden |  | IM C3000 |
| `sslEncryptSettingStatus_DES_40` | hidden |  |  |
| `sslEncryptSettingStatus_DES_40box` | hidden |  |  |
| `sslEncryptSettingStatus_DES_56` | hidden |  |  |
| `sslEncryptSettingStatus_DES_56box` | hidden |  |  |
| `sslEncryptSettingStatus_RC2_128` | hidden |  |  |
| `sslEncryptSettingStatus_RC2_128box` | hidden |  |  |
| `sslEncryptSettingStatus_RC2_40` | hidden |  |  |
| `sslEncryptSettingStatus_RC2_40box` | hidden |  |  |
| `sslEncryptSettingStatus_RC2_56` | hidden |  |  |
| `sslEncryptSettingStatus_RC2_56box` | hidden |  |  |
| `sslEncryptSettingStatus_RC4_128` | checkbox | 128bit |  |
| `tmp3DES_168` | hidden |  | IM C3000 |
| `tmpAES_128` | hidden |  | IM C3000 |
| `tmpAES_256` | hidden |  | IM C3000 |
| `tmpRC4_128` | hidden |  | IM C3000 |
| `tmpSSL2` | hidden |  | IM C3000 |
| `tmpSSL3` | hidden |  | IM C3000 |
| `tmpTLS` | hidden |  | IM C3000 |
| `tmpTLS11` | hidden |  | IM C3000 |
| `tmpTLS12` | hidden |  | IM C3000 |

Labels shown: DIGEST / Active Inactive; Encryption Strength Setting / 3DES; Encryption Strength Setting / AES; Encryption Strength Setting / RC4; KEY EXCHANGE / Active Inactive; SSL/TLS / Active Inactive; SSL/TLS / Certificate Status; SSL/TLS / Permit SSL/TLS Communication; SSL/TLS Version / Active Inactive


### `websys/config/getSiteCertConfig.cgi` – Root Certificate

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setSiteCertConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `command` | hidden |  |  |
| `siteCertBody` | file |  |  |
| `siteCertChecking` | radio | Active, Inactive |  |

Labels shown: Import Root Certificate / Root Certificate to Import; Import Site Certificate / Site Certificate to Import; Imported Root Certificate / Issued to; Imported Site Certificate / Issued to; Root Certificate Check; Site Certificate Check


### `websys/config/getSystemConfig.cgi` – System

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setSystemConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `cheetahSaveEnergy` | radio | Off, On (Energy Saving) | IM C3000, SP C360SNw |
| `coverTray` | select | Bypass Tray, None, Tray 1, Tray 2, Tray 3, Tray 4 | IM C3000, MP C3003 |
| `coverTrayAtFuncOnly` | hidden |  | IM C3000, MP C3003 |
| `coverTrayAtFuncOnly0` | radio | At Mode Selected, Full Time | IM C3000, MP C3003 |
| `coverTrayDpx` | hidden |  | IM C3000, MP C3003 |
| `coverTrayDpx0` | radio | Off, On | IM C3000, MP C3003 |
| `deviceName` | text |  |  |
| `enableADFActionSetting` | radio | Productive Mode, Silent Mode | IM C3000 |
| `enableCompatibleID` | radio | Active, Inactive | IM C3000, MP C3003 |
| `enableCompositionChange` | radio | Active, Inactive | MP C3003 |
| `enableFirmUpdate` | radio | Active, Inactive | MP C3003 |
| `enableFixPDFA` | radio | Active, Inactive |  |
| `enableHumanDetect` | radio | Active, Inactive | IM C3000 |
| `enableIPDisplay` | radio | Active, Inactive |  |
| `enableMediaToPrint` | radio | Allow, Prohibit |  |
| `enableNetUnconnected` | radio | Display, Do not Display | IM C3000 |
| `enablePrtPriorityTime` | radio | Immediate, Set Time | IM C3000, MP C3003 |
| `enableRemotePowerOn` | radio | Active, Inactive | IM C3000 |
| `enableRemotePrintProhibit` | radio | Do not Prohibit, Prohibit | IM C3000 |
| `enableScanToMedia` | radio | Allow, Prohibit |  |
| `enableSpooler` | radio | Active, Inactive | IM C3000, MP C3003 |
| `enableStopKeySetting` | select | All Jobs, All Jobs Being Executed, All Print Job, Only Job Being Operated |  |
| `lockPrinterMenu` | select | Level 1, Level 2, Off |  |
| `logoutJobCancel` | radio | Active, Inactive | IM C3000 |
| `networklineDisShutdown` | radio | Off, On | IM C3000, SP C360SNw |
| `operationAcquisition` | radio | Allow, Prohibit | IM C3000 |
| `outTray` | select | Finisher Shift Tray, Finisher Upper Tray, Internal Tray 1, Internal Tray 2 | MP C3003 |
| `outTrayCopy` | select | Finisher Shift Tray, Finisher Upper Tray, Internal Tray 1, Internal Tray 2 | MP C3003 |
| `outTrayCsv` | select | Finisher Shift Tray, Finisher Upper Tray, Internal Tray 1, Internal Tray 2 | MP C3003 |
| `primaryInTray` | select | Bypass Tray, Tray 1, Tray 2, Tray 3, Tray 4 |  |
| `primaryInTrayCopy` | select | Bypass Tray, Tray 1, Tray 2, Tray 3, Tray 4 |  |
| `prtPriorityList` | select | Copier/Document Server, Display Mode, Interleave, Job Order, Printer, Switch Every Specified No. of Sheets | IM C3000, MP C3003 |
| `prtPriorityTime` | text |  | IM C3000, MP C3003 |
| `slipSheetTray` | select | Bypass Tray, None, Tray 1, Tray 2, Tray 3, Tray 4 | IM C3000, MP C3003 |
| `slipSheetTrayAtFuncOnly` | hidden |  | IM C3000, MP C3003 |
| `slipSheetTrayAtFuncOnly0` | radio | At Mode Selected, Full Time | IM C3000, MP C3003 |
| `slipSheetTrayDpx` | hidden |  | IM C3000, MP C3003 |
| `slipSheetTrayDpx0` | radio | Off, On | IM C3000, MP C3003 |
| `smbComment` | text |  |  |
| `sysLocation` | text |  |  |
| `uwvgaPanelLang1` | select | Brazilian Português, Català, Dansk, Deutsch, English, Español, Français, Greek, Italiano, Japanese, Magyar, Nederlands, None, Norsk, Polski, Português, Simplified Chinese, Suomi, Svenska, Traditional  | MP C3003 |
| `uwvgaPanelLang2` | select | Brazilian Português, Català, Dansk, Deutsch, English, Español, Français, Greek, Italiano, Japanese, Magyar, Nederlands, None, Norsk, Polski, Português, Simplified Chinese, Suomi, Svenska, Traditional  | MP C3003 |
| `uwvgaPanelLang3` | select | Brazilian Português, Català, Dansk, Deutsch, English, Español, Français, Greek, Italiano, Japanese, Magyar, Nederlands, None, Norsk, Polski, Português, Simplified Chinese, Suomi, Svenska, Traditional  | MP C3003 |
| `uwvgaPanelLang4` | select | Brazilian Português, Català, Dansk, Deutsch, English, Español, Français, Greek, Italiano, Japanese, Magyar, Nederlands, None, Norsk, Polski, Português, Simplified Chinese, Suomi, Svenska, Traditional  | MP C3003 |
| `uwvgaPanelLang5` | select | Brazilian Português, Català, Dansk, Deutsch, English, Español, Français, Greek, Italiano, Japanese, Magyar, Nederlands, None, Norsk, Polski, Português, Simplified Chinese, Suomi, Svenska, Traditional  | MP C3003 |

Labels shown: * If [On] is set only applications not using machine are available and electricity consumption is reduced. Using machine may take some time as it has to be started up before being used. / Active Inactive; * If [On] is set only applications not using machine are available and electricity consumption is reduced. Using machine may take some time as it has to be started up before being used. / Allow Prohibit; * If [On] is set only applications not using machine are available and electricity consumption is reduced. Using machine may take some time as it has to be started up before being used. / Display Do not Display; * If [On] is set only applications not using machine are available and electricity consumption is reduced. Using machine may take some time as it has to be started up before being used. / On Off; * If [On] is set only applications not using machine are available and electricity consumption is reduced. Using machine may take some time as it has to be started up before being used. / Silent Mode Productive Mode; Cover Sheet Tray / Tray to set; Display Panel Language / Active Inactive; Display Panel Language / All Print Job Only Job Being Operated; Display Panel Language / Function Reset Timer; Display Panel Language / Language 1; Display Panel Language / Language 2; Display Panel Language / Language 3; Display Panel Language / Language 4; Display Panel Language / Language 5; Display Panel Language / Print Priority; Display Panel Language / Protect Printer Display Panel; Display Panel Language / seconds; General Settings / Active Inactive; General Settings / All Print Job Only Job Being Operated; General Settings / Comment; General Settings / Device Name; General Settings / Function Reset Timer; General Settings / Interleave Priority; General Settings / Location; General Settings / Protect Printer Display Panel; General Settings / Stop Key to Suspend Print Job; General Settings / seconds; Media Slot Use / Active Inactive; Media Slot Use / Allow Prohibit; Media Slot Use / On (Energy Saving) Off; Media Slot Use / Prohibit Do not Prohibit; Output Tray / Copier; Output Tray / Document Server; Output Tray / Printer; Paper Tray Priority / Copier; Paper Tray Priority / Printer; Slip Sheet Tray / Tray to set; [Note] The following settings will be unavailable without a tray setting. / At Mode Selected Full Time; [Note] The following settings will be unavailable without a tray setting. / On Off


### `websys/config/getTimerConfig.cgi` – Timer

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setTimerConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `EDateD` | text |  | IM C3000, MP C3003 |
| `EDateM` | text |  | IM C3000, MP C3003 |
| `EDateY` | text |  | IM C3000, MP C3003 |
| `FDateD` | text |  | IM C3000, MP C3003 |
| `FDateM` | text |  | IM C3000, MP C3003 |
| `FDateY` | text |  | IM C3000, MP C3003 |
| `autoLogoutTimeout` | text |  |  |
| `autoOffTimeout` | hidden |  |  |
| `autoOffTimeout_min` | text |  |  |
| `autoOffTimeout_sec` | hidden |  |  |
| `autoPowerOnEnable` | radio | Active, Inactive | IM C3000, MP C3003 |
| `autoResetTimeoutCopy` | text |  |  |
| `autoResetTimeoutPrn` | text |  |  |
| `autoResetTimeoutScan` | text |  |  |
| `code` | text |  | IM C3000 |
| `codeEnable` | radio | Off, On | IM C3000 |
| `enableAutoLogoutTimeout` | radio | Off, On |  |
| `enableAutoResetTimeoutCopy` | radio | Off, On |  |
| `enableAutoResetTimeoutPrn` | radio | Off, On |  |
| `enableAutoResetTimeoutScan` | radio | Off, On |  |
| `enableFixedOffTimeout` | radio | Off, On |  |
| `enableFixedOnTiming` | radio | On Operating Control Panel, On Printing |  |
| `enableSystemResetTimeout` | radio | Off, On |  |
| `endTime` | hidden |  | IM C3000, MP C3003 |
| `energySaveOffTimer` | select | Active (Daily), Active (Day of the Week), Inactive | IM C3000, MP C3003 |
| `fixedOffTimeout` | hidden |  |  |
| `fixedOffTimeout_min` | text |  |  |
| `fixedOffTimeout_sec` | text |  |  |
| `rebootConfirmed` | hidden |  |  |
| `startTime` | hidden |  | IM C3000, MP C3003 |
| `systemResetTimeout` | text |  |  |
| `wkTimer` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#10` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#11` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#12` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#13` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#14` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#15` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#16` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#17` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#18` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#19` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#2` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#20` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#21` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#22` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#23` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#24` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#25` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#26` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#27` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#28` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#29` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#3` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#30` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#31` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#32` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#33` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#34` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#35` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#36` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#37` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#38` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#39` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#4` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#40` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#41` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#42` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#43` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#44` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#45` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#46` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#47` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#48` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#5` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#6` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#7` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#8` | hidden |  | IM C3000, MP C3003 |
| `wkTimer#9` | hidden |  | IM C3000, MP C3003 |
| `wkTimerC1D1_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC1D1_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC1D1_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D1_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D2_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC1D2_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC1D2_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D2_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D3_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC1D3_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC1D3_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D3_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D4_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC1D4_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC1D4_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D4_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D5_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC1D5_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC1D5_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D5_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D6_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC1D6_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC1D6_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D6_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D7_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC1D7_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC1D7_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D7_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D8_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC1D8_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC1D8_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC1D8_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D1_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC2D1_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC2D1_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D1_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D2_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC2D2_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC2D2_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D2_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D3_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC2D3_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC2D3_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D3_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D4_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC2D4_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC2D4_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D4_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D5_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC2D5_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC2D5_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D5_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D6_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC2D6_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC2D6_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D6_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D7_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC2D7_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC2D7_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D7_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D8_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC2D8_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC2D8_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC2D8_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D1_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC3D1_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC3D1_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D1_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D2_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC3D2_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC3D2_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D2_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D3_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC3D3_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC3D3_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D3_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D4_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC3D4_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC3D4_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D4_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D5_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC3D5_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC3D5_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D5_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D6_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC3D6_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC3D6_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D6_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D7_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC3D7_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC3D7_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D7_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D8_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC3D8_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC3D8_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC3D8_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D1_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC4D1_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC4D1_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D1_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D2_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC4D2_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC4D2_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D2_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D3_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC4D3_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC4D3_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D3_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D4_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC4D4_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC4D4_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D4_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D5_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC4D5_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC4D5_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D5_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D6_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC4D6_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC4D6_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D6_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D7_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC4D7_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC4D7_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D7_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D8_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC4D8_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC4D8_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC4D8_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D1_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC5D1_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC5D1_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D1_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D2_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC5D2_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC5D2_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D2_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D3_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC5D3_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC5D3_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D3_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D4_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC5D4_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC5D4_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D4_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D5_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC5D5_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC5D5_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D5_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D6_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC5D6_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC5D6_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D6_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D7_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC5D7_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC5D7_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D7_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D8_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC5D8_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC5D8_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC5D8_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D1_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC6D1_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC6D1_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D1_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D2_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC6D2_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC6D2_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D2_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D3_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC6D3_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC6D3_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D3_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D4_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC6D4_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC6D4_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D4_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D5_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC6D5_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC6D5_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D5_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D6_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC6D6_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC6D6_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D6_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D7_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC6D7_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC6D7_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D7_min` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D8_boolean` | checkbox | Active | IM C3000, MP C3003 |
| `wkTimerC6D8_evt` | select | Cancel Weekly Timer Code, Enter Sleep Mode, Main Power Off, Main Power On, None | IM C3000, MP C3003 |
| `wkTimerC6D8_hour` | text |  | IM C3000, MP C3003 |
| `wkTimerC6D8_min` | text |  | IM C3000, MP C3003 |
| `wkTimerStatus` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#10` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#11` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#12` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#13` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#14` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#15` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#16` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#17` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#18` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#19` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#2` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#20` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#21` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#22` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#23` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#24` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#25` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#26` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#27` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#28` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#29` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#3` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#30` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#31` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#32` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#33` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#34` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#35` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#36` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#37` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#38` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#39` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#4` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#40` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#41` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#42` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#43` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#44` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#45` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#46` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#47` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#48` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#5` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#6` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#7` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#8` | hidden |  | IM C3000, MP C3003 |
| `wkTimerStatus#9` | hidden |  | IM C3000, MP C3003 |

Labels shown: * Time format: (hh:mm) / Active Inactive; * Time format: (hh:mm) / Daily; * Time format: (hh:mm) / Friday; * Time format: (hh:mm) / Monday; * Time format: (hh:mm) / On Off; * Time format: (hh:mm) / Saturday; * Time format: (hh:mm) / Sunday; * Time format: (hh:mm) / Thursday; * Time format: (hh:mm) / Tuesday; * Time format: (hh:mm) / Wednesday; * Time format: (hh:mm) / Weekly Timer 1; Auto Logout Timer; Copier Auto Reset Timer; Copier/Document Server Auto Reset Timer; Exit Fusing Unit Off Mode; Fusing Unit Off Mode On/Off; Fusing Unit Off Mode Timer; Printer Auto Reset Timer; Scanner Auto Reset Timer; Sleep Mode Timer; System Auto Reset Timer; Weekly Timer: / Weekly Timer; seconds


### `websys/config/getUserAuthenticationManager.cgi` – User Authentication Management

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setUserAuthenticationManager.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `exclusionHostFrom` | text |  | IM C3000 |
| `exclusionHostFrom#2` | text |  | IM C3000 |
| `exclusionHostFrom#3` | text |  | IM C3000 |
| `exclusionHostFrom#4` | text |  | IM C3000 |
| `exclusionHostFrom#5` | text |  | IM C3000 |
| `exclusionHostIpv6MaskBase` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskBase#2` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskBase#3` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskBase#4` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskBase#5` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskBaseBox` | text |  | IM C3000 |
| `exclusionHostIpv6MaskBaseBox#2` | text |  | IM C3000 |
| `exclusionHostIpv6MaskBaseBox#3` | text |  | IM C3000 |
| `exclusionHostIpv6MaskBaseBox#4` | text |  | IM C3000 |
| `exclusionHostIpv6MaskBaseBox#5` | text |  | IM C3000 |
| `exclusionHostIpv6MaskLen` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskLen#2` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskLen#3` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskLen#4` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskLen#5` | hidden |  | IM C3000 |
| `exclusionHostIpv6MaskLenBox` | text |  | IM C3000 |
| `exclusionHostIpv6MaskLenBox#2` | text |  | IM C3000 |
| `exclusionHostIpv6MaskLenBox#3` | text |  | IM C3000 |
| `exclusionHostIpv6MaskLenBox#4` | text |  | IM C3000 |
| `exclusionHostIpv6MaskLenBox#5` | text |  | IM C3000 |
| `exclusionHostIpv6RangeFrom` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeFrom#2` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeFrom#3` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeFrom#4` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeFrom#5` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeFromBox` | text |  | IM C3000 |
| `exclusionHostIpv6RangeFromBox#2` | text |  | IM C3000 |
| `exclusionHostIpv6RangeFromBox#3` | text |  | IM C3000 |
| `exclusionHostIpv6RangeFromBox#4` | text |  | IM C3000 |
| `exclusionHostIpv6RangeFromBox#5` | text |  | IM C3000 |
| `exclusionHostIpv6RangeTo` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeTo#2` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeTo#3` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeTo#4` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeTo#5` | hidden |  | IM C3000 |
| `exclusionHostIpv6RangeToBox` | text |  | IM C3000 |
| `exclusionHostIpv6RangeToBox#2` | text |  | IM C3000 |
| `exclusionHostIpv6RangeToBox#3` | text |  | IM C3000 |
| `exclusionHostIpv6RangeToBox#4` | text |  | IM C3000 |
| `exclusionHostIpv6RangeToBox#5` | text |  | IM C3000 |
| `exclusionHostIpv6Select` | hidden |  | IM C3000 |
| `exclusionHostIpv6Select#2` | hidden |  | IM C3000 |
| `exclusionHostIpv6Select#3` | hidden |  | IM C3000 |
| `exclusionHostIpv6Select#4` | hidden |  | IM C3000 |
| `exclusionHostIpv6Select#5` | hidden |  | IM C3000 |
| `exclusionHostIpv6SelectBox1` | radio |  | IM C3000 |
| `exclusionHostIpv6SelectBox2` | radio |  | IM C3000 |
| `exclusionHostIpv6SelectBox3` | radio |  | IM C3000 |
| `exclusionHostIpv6SelectBox4` | radio |  | IM C3000 |
| `exclusionHostIpv6SelectBox5` | radio |  | IM C3000 |
| `exclusionHostTo` | text |  | IM C3000 |
| `exclusionHostTo#2` | text |  | IM C3000 |
| `exclusionHostTo#3` | text |  | IM C3000 |
| `exclusionHostTo#4` | text |  | IM C3000 |
| `exclusionHostTo#5` | text |  | IM C3000 |
| `isSubmitEnable` | hidden |  |  |
| `printerJob` | select |  | IM C3000 |
| `title` | hidden |  |  |
| `usb` | radio |  | IM C3000 |
| `userAuthenticationMethod` | select |  |  |
| `userAuthenticationMethodInfo` | hidden |  |  |
| `userAuthenticationMethodInfo#2` | hidden |  |  |
| `userAuthenticationMethodInfo#3` | hidden |  |  |
| `userAuthenticationMethodInfo#4` | hidden |  |  |
| `userAuthenticationMethodInfo#5` | hidden |  |  |
| `userAuthenticationMethodInfo#6` | hidden |  | MP C3003 |
| `userAuthenticationRW` | hidden |  |  |
| `userCodeCopy` | hidden |  | IM C3000 |
| `userCodeCopy#2` | hidden |  | IM C3000 |
| `userCodeCopy#3` | hidden |  | IM C3000 |
| `userCodeCopy#4` | hidden |  | IM C3000 |
| `userCodeCopyCheck` | hidden |  | IM C3000 |
| `userCodeCopybox` | checkbox |  | IM C3000 |
| `userCodeCopybox#2` | checkbox |  | IM C3000 |
| `userCodeCopybox#3` | checkbox |  | IM C3000 |
| `userCodeCopybox#4` | checkbox |  | IM C3000 |
| `userCodeDocumentBox` | hidden |  | IM C3000 |
| `userCodeDocumentBoxbox` | checkbox |  | IM C3000 |
| `userCodeFax` | hidden |  | IM C3000 |
| `userCodeFaxbox` | checkbox |  | IM C3000 |
| `userCodeMfpBrowser` | hidden |  | IM C3000 |
| `userCodeMfpBrowserbox` | checkbox |  | IM C3000 |
| `userCodePrinter` | hidden |  | IM C3000 |
| `userCodePrinter#2` | hidden |  | IM C3000 |
| `userCodePrinter#3` | hidden |  | IM C3000 |
| `userCodePrinter#4` | hidden |  | IM C3000 |
| `userCodePrinterbox` | checkbox |  | IM C3000 |
| `userCodePrinterbox#2` | hidden |  | IM C3000 |
| `userCodePrinterbox#3` | checkbox |  | IM C3000 |
| `userCodePrinterbox#4` | checkbox |  | IM C3000 |
| `userCodeScaner` | hidden |  | IM C3000 |
| `userCodeScanerbox` | checkbox |  | IM C3000 |


### `websys/deliMail/deliConfGet.cgi` – File Transfer

Models: IM C3000, MP C3003, SP C360SNw · saves to: `deliConfSet.cgi, deliConfSetPasswd.cgi, mailConfSet.cgi, mailConfSetPasswd.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `ftpUserName` | text |  | IM C3000, MP C3003 |
| `methodName` | hidden |  |  |
| `paramControl` | hidden |  |  |
| `passwdKind` | hidden |  |  |
| `sessionControl` | hidden |  |  |
| `smbUserName` | text |  |  |

Labels shown: FTP Password; FTP User Name; SMB Password; SMB User Name


### `websys/deliMail/mailConfGet.cgi` – Email

Models: IM C3000, MP C3003, SP C360SNw · saves to: `deliConfSet.cgi, deliConfSetPasswd.cgi, mailConfSet.cgi, mailConfSetPasswd.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `adminMailAddress` | text |  |  |
| `imapRcvPort` | hidden |  | IM C3000, MP C3003 |
| `imapRcvPortUi` | text |  | IM C3000 |
| `mailSignature` | textarea |  | IM C3000, MP C3003 |
| `mailSignatureOut_imageExists` | hidden |  | IM C3000 |
| `methodName` | hidden |  |  |
| `mirsMailAddress` | hidden |  | IM C3000, MP C3003 |
| `mirsMailAddressUi` | text |  | IM C3000 |
| `mirsMailRcv` | hidden | Off, On | IM C3000, MP C3003 |
| `mirsMailRcvUi` | radio | Off, On | IM C3000 |
| `mirsUserName` | hidden |  | IM C3000, MP C3003 |
| `mirsUserNameUi` | text |  | IM C3000 |
| `oauthFaxStatus` | hidden |  | IM C3000 |
| `oauthIsUseHidden` | hidden |  | IM C3000 |
| `oauthMailAccountKind` | hidden |  |  |
| `oauthMirsStatus` | hidden |  | IM C3000 |
| `paramControl` | hidden |  |  |
| `passwdKind` | hidden |  |  |
| `popAuthType` | select | Active, Auto Select, Inactive |  |
| `popBefSmtp` | hidden | Off, On |  |
| `popBefSmtpUi` | radio | Off, On | IM C3000 |
| `popMailAddress` | hidden |  |  |
| `popMailAddressUi` | text |  | IM C3000 |
| `popPbsWait` | hidden |  |  |
| `popPbsWaitUi` | text |  | IM C3000 |
| `popRcvPort` | hidden |  |  |
| `popRcvPortUi` | text |  | IM C3000 |
| `popServerName` | hidden |  |  |
| `popServerNameUi` | text |  | IM C3000 |
| `popUserName` | hidden |  |  |
| `popUserNameUi` | text |  | IM C3000 |
| `rcvInterval` | hidden |  | IM C3000, MP C3003 |
| `rcvIntervalSwitch` | hidden | Off, On | IM C3000, MP C3003 |
| `rcvIntervalSwitchUi` | radio | Off, On | IM C3000 |
| `rcvIntervalUi` | text |  | IM C3000, MP C3003 |
| `rcvLimitSize` | hidden |  | IM C3000, MP C3003 |
| `rcvLimitSizeUi` | text |  | IM C3000 |
| `rcvMailKeeping` | hidden | All, Errors only, Off | IM C3000, MP C3003 |
| `rcvMailKeepingUi` | select | All, Errors only, Off | IM C3000 |
| `rcvProtocol` | hidden | IMAP4, POP3, SMTP | IM C3000, MP C3003 |
| `rcvProtocolUi` | select | IMAP4, POP3, SMTP | IM C3000 |
| `senderAutoAssign` | radio | Off, On | IM C3000, SP C360SNw |
| `sessionControl` | hidden |  |  |
| `smtpAuth` | hidden |  |  |
| `smtpAuthMailAddress` | text |  |  |
| `smtpAuthMethod` | radio | Basic Authentication, OAuth2.0 (for Exchange Online) |  |
| `smtpAuthMethodHidden` | hidden |  |  |
| `smtpAuthMethodRole` | hidden |  |  |
| `smtpAuthStatus` | hidden |  |  |
| `smtpAuthType` | hidden |  |  |
| `smtpAuthTypeUi` | select | Active, Auto Select, Inactive |  |
| `smtpAuthUi` | radio | Off, On |  |
| `smtpOverSSL` | hidden |  |  |
| `smtpOverSSLUiRadio` | radio | Off, On |  |
| `smtpSendPort` | hidden |  |  |
| `smtpSendPortUi` | text |  |  |
| `smtpServerName` | text |  |  |
| `smtpUserName` | text |  |  |

Labels shown: Administrator Email Address; Authentication Method for Sending Email / Authentication Method; Auto Specify Sender Name; Create Email Signature / Image of Signature; Create Email Signature / Signature; Create Email Signature / Signature Image Preview; Email Communication Port / IMAP4 Reception Port No.; Email Communication Port / POP3 Reception Port No.; Email Notification Account / Email Notification E-mail Address; Email Notification Account / Email Notification Password; Email Notification Account / Email Notification User Name; Email Notification Account / Receive Email Notification; POP before SMTP / POP Auth. Encryption; POP before SMTP / POP Email Address; POP before SMTP / POP Password; POP before SMTP / POP Port No.; POP before SMTP / POP Server Name; POP before SMTP / POP User Name; POP before SMTP / POP before SMTP; POP before SMTP / Timeout setting after POP Auth.; POP3/IMAP4 / POP3/IMAP4 Encryption; POP3/IMAP4 / POP3/IMAP4 Server Name; Reception / Email Reception Interval; Reception / Email Storage in Server; Reception / Max. Reception Email Size; Reception / Reception Protocol; Reception / minute(s); SMTP / Authentication Email Address; SMTP / Authentication Password; SMTP / Authentication User Name; SMTP / OAuth 2.0 Authentication; SMTP / SMTP Auth. Encryption; SMTP / SMTP Authentication; SMTP / SMTP Port No.; SMTP / SMTP Server Name; SMTP / Use Secure Connection (SSL)


### `websys/easySecurity/getEasySecurity.cgi` – To use this machine safely

Models: IM C3000, SP C360SNw · saves to: `setEasySecurity.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `noTransEasySec` | hidden |  |  |
| `securityGuideVal` | radio | Off Show messages to alert you to settings that have securit, On |  |
| `transSec` | checkbox | Security Precautions Operating precautions We recommend you  |  |

Labels shown: Summary / Do not display this screen at the next log in.; Summary / Show Security Guide; Unspecified number of users on the Internet can access your network.


### `websys/extendedSecurity/getExtendedSecurity.cgi`

Models: IM C3000, SP C360SNw · saves to: `setExtendedSecurity.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `acessViolatSetting` | radio | Off, On |  |
| `chgFirmwareStruct` | radio | Do not Prohibit, Prohibit | IM C3000 |
| `denialDurth` | text |  |  |
| `deviceAccessCount` | text |  |  |
| `deviceDelayTime` | text |  |  |
| `deviceMeasureTime` | text |  |  |
| `deviceSimultnsLimit` | text |  |  |
| `driverEncryptKey` | select | AES, DES, Simple Encryption |  |
| `hideInternalComPort` | radio | Active, Inactive | IM C3000 |
| `hideOperationReturnPort` | radio | Active, Inactive | IM C3000 |
| `methodName` | hidden |  |  |
| `monitorInterval` | text |  |  |
| `paramControl` | hidden |  |  |
| `passwdAccessCount` | text |  |  |
| `passwdEntryLimit` | text |  |  |
| `passwdMeasureTime` | text |  |  |
| `remoteService` | select | Do not Prohibit, Prohibit, Prohibit Some Services |  |
| `setBySnmpv1v2` | radio | Do not Prohibit, Prohibit |  |
| `updateFirmware` | radio | Do not Prohibit, Prohibit |  |
| `userEncryptStatus` | hidden |  |  |
| `userHostLimit` | text |  |  |
| `usrLang` | hidden |  |  |
| `wayTo` | hidden |  |  |

Labels shown: @Remote Service; Change Firmware Structure; Denial Duration for Access Violation; Device Access Violation / Authentication Delay Time; Device Access Violation / Maximum Allowed Number of Access; Device Access Violation / Measurement Time; Device Access Violation / Simultaneous Access Host Limit; Driver Encryption Key: Encryption Strength; Hide Control Panel Recovery Port; Hide Internal Communication Port; Managed User Host Limit; Password Entry Host Limit; Password Entry Violation / Maximum Allowed Number of Access; Password Entry Violation / Measurement Time; Security Setting for Access Violation; Settings by SNMPv1, v2; Status Monitor Interval; Update Firmware


### `websys/getEcoCounter.cgi` – Eco-friendly Counter

Models: IM C3000, MP C3003 · saves to: `setEcoCounter.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `downloadType` | hidden |  | IM C3000 |
| `userCounterListCount` | select | 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 5, 6, 7, 8, 9 |  |
| `userCounterListOffset` | hidden |  |  |
| `userCounterListPage` | text |  |  |

Labels shown: Count Period (Current): 04 / 06 / 2015 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / 00342488; Count Period (Current): 04 / 06 / 2015 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / 1 / 1; Count Period (Current): 04 / 06 / 2015 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Current; Count Period (Current): 04 / 06 / 2015 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Registration No.; Count Period (Current): 04 / 06 / 2015 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Total Print Pages; Count Period (Current): 07 / 02 / 2024 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / 00009806; Count Period (Current): 07 / 02 / 2024 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / 00013; Count Period (Current): 07 / 02 / 2024 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / 1 / 1; Count Period (Current): 07 / 02 / 2024 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Current; Count Period (Current): 07 / 02 / 2024 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Registration No.; Count Period (Current): 07 / 02 / 2024 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Total Print Pages; Count Period (Current): 30 / 11 / 2026 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / 00000000; Count Period (Current): 30 / 11 / 2026 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / 1 / 1; Count Period (Current): 30 / 11 / 2026 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Current; Count Period (Current): 30 / 11 / 2026 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Registration No.; Count Period (Current): 30 / 11 / 2026 - -- / -- / ---- Count Period (Previous): -- / -- / ---- - -- / -- / ---- / Total Print Pages


### `websys/interface/getWvLan.cgi` – Wireless LAN Settings

Models: IM C3000, SP C360SNw · saves to: `setWvLan.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `channel` | select | 1, 10, 11, 2, 3, 36, 4, 40, 44, 48, 5, 6, 7, 8, 9 |  |
| `deviceName` | text |  |  |
| `event` | hidden |  |  |
| `nvSSID` | text |  |  |
| `pageState` | hidden |  |  |
| `password` | text |  |  |
| `selectedIF` | select | Ethernet, Wireless LAN |  |
| `wepKeyNum` | select | 1, 2, 3, 4 |  |
| `wpaAuth` | radio | WPA2, WPA2-PSK |  |
| `wvLanMode` | select | 802.11 Ad-hoc Mode, Direct Connection Mode, Direct Connection: Group Owner Mode, Infrastructure Mode |  |
| `wvLanSecType` | select | Inactive, WEP, WPA2 |  |

Labels shown: * Ethernet and Wireless LAN (Direct Connection: Group Owner Mode) are activated simultaneously in Direct Connection: Group Owner Mode. / Channel; * Ethernet and Wireless LAN (Direct Connection: Group Owner Mode) are activated simultaneously in Direct Connection: Group Owner Mode. / SSID; * Ethernet and Wireless LAN (Direct Connection: Group Owner Mode) are activated simultaneously in Direct Connection: Group Owner Mode. / Security Method; Default device name is automatically set if no name is entered. / Connection Password; Direct Connection Settings / Device Name; General Settings / Available Wireless LAN; General Settings / Communication Mode; General Settings / Firmware Version; General Settings / MAC Address; General Settings / Network; General Settings / Wireless Signal Status; Values in parentheses( ) indicate current operating parameters. / LAN Type; WEP Settings / WEP Authentication; WEP Settings / WEP Key Number; WPA2 Settings / WPA2 Authentication Method; WPA2 Settings / WPA2 Encryption Method


### `websys/jobList/jobListGetHistory.cgi` – Job History

Models: IM C3000, MP C3003, SP C360SNw · saves to: `jobListSetHistory.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `appliKind` | select |  |  |
| `appliKindIn` | hidden |  |  |
| `listCount` | select |  |  |
| `listCountIn` | hidden |  |  |
| `pageNumber` | hidden |  |  |
| `pageNumberIn` | hidden |  |  |
| `pageSpecifiedIn` | hidden |  |  |
| `pages` | text |  |  |
| `paramControl` | hidden |  |  |
| `prevScene` | hidden |  |  |
| `selectedJobId` | hidden |  |  |
| `selectedReservationId` | hidden |  |  |


### `websys/jobList/jobListGetList.cgi` – Current/Waiting Jobs

Models: IM C3000, MP C3003, SP C360SNw · saves to: `jobListSetList.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `appliKind` | select |  | IM C3000, MP C3003 |
| `appliKindIn` | hidden |  |  |
| `listCount` | select |  |  |
| `listCountIn` | hidden |  |  |
| `pageNumber` | hidden |  |  |
| `pageNumberIn` | hidden |  |  |
| `pageSpecifiedIn` | hidden |  |  |
| `pages` | text |  |  |
| `paramControl` | hidden |  |  |
| `prevScene` | hidden |  |  |
| `selectedJobId` | hidden |  |  |
| `selectedReservationId` | hidden |  |  |
| `shiftCount` | hidden |  |  |


### `websys/ldapServer/ldapServerGetFunc.cgi` – LDAP Server

Models: IM C3000, MP C3003, SP C360SNw · saves to: `ldapServerSetFunc.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `authInfo` | hidden |  |  |
| `enableLdap` | radio | Off, On | IM C3000, MP C3003 |
| `ldapServerNumSelected` | radio | 1, 2, 3, 4, 5 |  |

Labels shown: Identification Name / 1; Identification Name / 2; Identification Name / 3; Identification Name / 4; Identification Name / 5; LDAP Search; Program/Change/Delete / Change


### `websys/logTransfer/getLogTransfer.cgi` – SYSLOG Transfer Setting

Models: IM C3000 · saves to: `setLogTransfer.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `buttonKind` | hidden |  |  |
| `certEnableIn` | radio |  |  |
| `destAddressIn` | text |  |  |
| `destPortNumIn` | text |  |  |
| `transEnableForbiddenIn` | hidden |  |  |
| `transEnableIn` | radio |  |  |


### `websys/netw/getAccessCtrl.cgi` – Access Control

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setAccessCtrl.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `accessControl` | radio | Active, Inactive | IM C3000 |
| `ctrlRangeIPv6` | hidden |  |  |
| `ctrlRangeIPv6#2` | hidden |  |  |
| `ctrlRangeIPv6#3` | hidden |  |  |
| `ctrlRangeIPv6#4` | hidden |  |  |
| `ctrlRangeIPv6#5` | hidden |  |  |
| `ctrlRangeIPv6Base` | hidden |  |  |
| `ctrlRangeIPv6Base#2` | hidden |  |  |
| `ctrlRangeIPv6Base#3` | hidden |  |  |
| `ctrlRangeIPv6Base#4` | hidden |  |  |
| `ctrlRangeIPv6Base#5` | hidden |  |  |
| `ctrlRangeIPv6BaseBox` | text |  |  |
| `ctrlRangeIPv6BaseBox#2` | text |  |  |
| `ctrlRangeIPv6BaseBox#3` | text |  |  |
| `ctrlRangeIPv6BaseBox#4` | text |  |  |
| `ctrlRangeIPv6BaseBox#5` | text |  |  |
| `ctrlRangeIPv6Box1` | radio | Mask, Range |  |
| `ctrlRangeIPv6Box2` | radio | Mask, Range |  |
| `ctrlRangeIPv6Box3` | radio | Mask, Range |  |
| `ctrlRangeIPv6Box4` | radio | Mask, Range |  |
| `ctrlRangeIPv6Box5` | radio | Mask, Range |  |
| `ctrlRangeIPv6From` | hidden |  |  |
| `ctrlRangeIPv6From#2` | hidden |  |  |
| `ctrlRangeIPv6From#3` | hidden |  |  |
| `ctrlRangeIPv6From#4` | hidden |  |  |
| `ctrlRangeIPv6From#5` | hidden |  |  |
| `ctrlRangeIPv6FromBox` | text |  |  |
| `ctrlRangeIPv6FromBox#2` | text |  |  |
| `ctrlRangeIPv6FromBox#3` | text |  |  |
| `ctrlRangeIPv6FromBox#4` | text |  |  |
| `ctrlRangeIPv6FromBox#5` | text |  |  |
| `ctrlRangeIPv6MaskLen` | hidden |  |  |
| `ctrlRangeIPv6MaskLen#2` | hidden |  |  |
| `ctrlRangeIPv6MaskLen#3` | hidden |  |  |
| `ctrlRangeIPv6MaskLen#4` | hidden |  |  |
| `ctrlRangeIPv6MaskLen#5` | hidden |  |  |
| `ctrlRangeIPv6MaskLenBox` | text |  |  |
| `ctrlRangeIPv6MaskLenBox#2` | text |  |  |
| `ctrlRangeIPv6MaskLenBox#3` | text |  |  |
| `ctrlRangeIPv6MaskLenBox#4` | text |  |  |
| `ctrlRangeIPv6MaskLenBox#5` | text |  |  |
| `ctrlRangeIPv6To` | hidden |  |  |
| `ctrlRangeIPv6To#2` | hidden |  |  |
| `ctrlRangeIPv6To#3` | hidden |  |  |
| `ctrlRangeIPv6To#4` | hidden |  |  |
| `ctrlRangeIPv6To#5` | hidden |  |  |
| `ctrlRangeIPv6ToBox` | text |  |  |
| `ctrlRangeIPv6ToBox#2` | text |  |  |
| `ctrlRangeIPv6ToBox#3` | text |  |  |
| `ctrlRangeIPv6ToBox#4` | text |  |  |
| `ctrlRangeIPv6ToBox#5` | text |  |  |
| `rangeFrom` | text |  |  |
| `rangeFrom#2` | text |  |  |
| `rangeFrom#3` | text |  |  |
| `rangeFrom#4` | text |  |  |
| `rangeFrom#5` | text |  |  |
| `rangeTo` | text |  |  |
| `rangeTo#2` | text |  |  |
| `rangeTo#3` | text |  |  |
| `rangeTo#4` | text |  |  |
| `rangeTo#5` | text |  |  |

Labels shown: Access Control; IPv4 / Access Control Range 1; IPv4 / Access Control Range 2; IPv4 / Access Control Range 3; IPv4 / Access Control Range 4; IPv4 / Access Control Range 5; IPv6 / Mask; IPv6 / Range


### `websys/netw/getInterface.cgi` – Interface Settings

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setInterface.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `etherSecurity` | radio | Active, Inactive |  |
| `etherSpeed` | select | 100Mbps Full Duplex, 100Mbps Half Duplex, 10Mbps Full Duplex, 10Mbps Half Duplex, Auto Select: Disable 1Gbps, Auto Select: Enable 1Gbps |  |
| `selectedIF` | select | Ethernet, Wireless LAN | IM C3000, SP C360SNw |
| `usbEnable` | radio | Active, Inactive |  |

Labels shown: Ethernet / Ethernet Security; Ethernet / Ethernet Speed; Ethernet / MAC Address; Ethernet / Network; Network / LAN Type; USB / USB; USB Host / USB Host


### `websys/netw/getIppAuth.cgi` – IPP Authentication

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setIppAuth.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `ippAuth` | select | BASIC, DIGEST, Inactive |  |
| `password` | hidden |  |  |
| `password#10` | hidden |  |  |
| `password#2` | hidden |  |  |
| `password#3` | hidden |  |  |
| `password#4` | hidden |  |  |
| `password#5` | hidden |  |  |
| `password#6` | hidden |  |  |
| `password#7` | hidden |  |  |
| `password#8` | hidden |  |  |
| `password#9` | hidden |  |  |
| `password_edit` | password |  |  |
| `password_edit#10` | password |  |  |
| `password_edit#2` | password |  |  |
| `password_edit#3` | password |  |  |
| `password_edit#4` | password |  |  |
| `password_edit#5` | password |  |  |
| `password_edit#6` | password |  |  |
| `password_edit#7` | password |  |  |
| `password_edit#8` | password |  |  |
| `password_edit#9` | password |  |  |
| `userName` | text |  |  |
| `userName#10` | text |  |  |
| `userName#2` | text |  |  |
| `userName#3` | text |  |  |
| `userName#4` | text |  |  |
| `userName#5` | text |  |  |
| `userName#6` | text |  |  |
| `userName#7` | text |  |  |
| `userName#8` | text |  |  |
| `userName#9` | text |  |  |

Labels shown: Authentication; User Name 1; User Name 10; User Name 2; User Name 3; User Name 4; User Name 5; User Name 6; User Name 7; User Name 8; User Name 9


### `websys/netw/getKerberosConfig.cgi` – Kerberos Authentication

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setKerberosConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `encryptAlgo` | checkbox | AES256-CTS-HMAC-SHA1-96 |  |
| `encryptAlgo#2` | checkbox | AES128-CTS-HMAC-SHA1-96 |  |
| `encryptAlgo#3` | checkbox | DES3-CBC-SHA1 |  |
| `encryptAlgo#4` | checkbox | RC4-HMAC |  |
| `encryptAlgo#5` | checkbox | DES-CBC-MD5 |  |
| `kerberosDomainName1` | text |  |  |
| `kerberosDomainName2` | text |  |  |
| `kerberosDomainName3` | text |  |  |
| `kerberosDomainName4` | text |  |  |
| `kerberosDomainName5` | text |  |  |
| `kerberosEncryptAlgo` | hidden |  |  |
| `kerberosKDCName1` | text |  |  |
| `kerberosKDCName2` | text |  |  |
| `kerberosKDCName3` | text |  |  |
| `kerberosKDCName4` | text |  |  |
| `kerberosKDCName5` | text |  |  |
| `kerberosRealmName1` | text |  |  |
| `kerberosRealmName2` | text |  |  |
| `kerberosRealmName3` | text |  |  |
| `kerberosRealmName4` | text |  |  |
| `kerberosRealmName5` | text |  |  |

Labels shown: Encryption Algorithm / AES128-CTS-HMAC-SHA1-96; Encryption Algorithm / AES256-CTS-HMAC-SHA1-96; Encryption Algorithm / DES-CBC-MD5; Encryption Algorithm / DES3-CBC-SHA1; Encryption Algorithm / RC4-HMAC; Realm 1 / Domain Name; Realm 1 / KDC Server Name; Realm 1 / Realm Name; Realm 2 / Domain Name; Realm 2 / KDC Server Name; Realm 2 / Realm Name; Realm 3 / Domain Name; Realm 3 / KDC Server Name; Realm 3 / Realm Name; Realm 4 / Domain Name; Realm 4 / KDC Server Name; Realm 4 / Realm Name; Realm 5 / Domain Name; Realm 5 / KDC Server Name; Realm 5 / Realm Name


### `websys/netw/getPasswordLockConfig.cgi` – User Lockout Policy

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setPasswordLockConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `passwordLockAvailable` | radio | Active, Inactive |  |
| `passwordLockFreeEnable` | radio | Active, Inactive |  |
| `passwordLockFreeTime` | text |  |  |
| `passwordLockRetryTimes` | select | 1, 10, 2, 3, 4, 5, 6, 7, 8, 9 |  |

Labels shown: Lock Out User for; Lockout; Lockout Release Timer; Number of Attempts before Lockout


### `websys/netw/getSMIMEConfig.cgi` – S/MIME

Models: IM C3000, MP C3003 · saves to: `setSMIMEConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `actionMode` | select | Performance Priority, Security Priority |  |
| `algorithmType` | select | 3DES-168 bit, AES-128 bit, AES-256 bit, DES-56 bit, RC2-128 bit, RC2-40 bit, RC2-64 bit |  |
| `digestType` | select | MD5, SHA-256 bit, SHA-384 bit, SHA-512 bit, SHA1 |  |
| `isSubmitEnable` | hidden |  |  |
| `remoteLSSignMode` | select | Do not Use Signatures, Set Individually, Use Signatures |  |
| `scannerSignMode` | select | Do not Use Signatures, Set Individually, Use Signatures |  |

Labels shown: Encryption / Encryption Algorithm; Operation Mode / Operation Mode; Signature / Certificate Status; Signature / Digest Algorithm; Signature / When Sending Email by Scanner; Signature / When Transferring Files Stored in Document Server (Utility)


### `websys/netw/getSmb.cgi` – SMB

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setSmb.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `comment` | text |  | IM C3000, MP C3003 |
| `computerName` | text |  | IM C3000, MP C3003 |
| `notifyPrint` | radio | Active, Inactive | MP C3003 |
| `smb` | radio | Active, Inactive | IM C3000, MP C3003 |
| `smbPortNo` | radio | 139, 445 |  |
| `smbv2v3` | radio | Active, Inactive |  |
| `workgroupName` | text |  | IM C3000, MP C3003 |

Labels shown: Advanced Settings / Port Number; Advanced Settings / SMBv2/SMBv3; General Settings / Comment; General Settings / Computer Name; General Settings / Notify Print Completion; General Settings / Protocol; General Settings / Share Name; General Settings / Workgroup Name; SMB


### `websys/netw/getSnmp.cgi` – SNMP

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setSnmp.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `accessType` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#10` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#2` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#3` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#4` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#5` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#6` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#7` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#8` | select | Not Accessible, read-only, read-write, trap |  |
| `accessType#9` | select | Not Accessible, read-only, read-write, trap |  |
| `cmntyIpv4Addr` | text |  |  |
| `cmntyIpv4Addr#10` | text |  |  |
| `cmntyIpv4Addr#2` | text |  |  |
| `cmntyIpv4Addr#3` | text |  |  |
| `cmntyIpv4Addr#4` | text |  |  |
| `cmntyIpv4Addr#5` | text |  |  |
| `cmntyIpv4Addr#6` | text |  |  |
| `cmntyIpv4Addr#7` | text |  |  |
| `cmntyIpv4Addr#8` | text |  |  |
| `cmntyIpv4Addr#9` | text |  |  |
| `cmntyIpv6Addr` | text |  |  |
| `cmntyIpv6Addr#10` | text |  |  |
| `cmntyIpv6Addr#2` | text |  |  |
| `cmntyIpv6Addr#3` | text |  |  |
| `cmntyIpv6Addr#4` | text |  |  |
| `cmntyIpv6Addr#5` | text |  |  |
| `cmntyIpv6Addr#6` | text |  |  |
| `cmntyIpv6Addr#7` | text |  |  |
| `cmntyIpv6Addr#8` | text |  |  |
| `cmntyIpv6Addr#9` | text |  |  |
| `cmntyName` | text |  |  |
| `cmntyName#10` | text |  |  |
| `cmntyName#2` | text |  |  |
| `cmntyName#3` | text |  |  |
| `cmntyName#4` | text |  |  |
| `cmntyName#5` | text |  |  |
| `cmntyName#6` | text |  |  |
| `cmntyName#7` | text |  |  |
| `cmntyName#8` | text |  |  |
| `cmntyName#9` | text |  |  |
| `cmntyProtIpv4` | hidden |  |  |
| `cmntyProtIpv4#10` | hidden |  |  |
| `cmntyProtIpv4#2` | hidden |  |  |
| `cmntyProtIpv4#3` | hidden |  |  |
| `cmntyProtIpv4#4` | hidden |  |  |
| `cmntyProtIpv4#5` | hidden |  |  |
| `cmntyProtIpv4#6` | hidden |  |  |
| `cmntyProtIpv4#7` | hidden |  |  |
| `cmntyProtIpv4#8` | hidden |  |  |
| `cmntyProtIpv4#9` | hidden |  |  |
| `cmntyProtIpv41` | radio | Active, Inactive |  |
| `cmntyProtIpv410` | radio | Active, Inactive |  |
| `cmntyProtIpv42` | radio | Active, Inactive |  |
| `cmntyProtIpv43` | radio | Active, Inactive |  |
| `cmntyProtIpv44` | radio | Active, Inactive |  |
| `cmntyProtIpv45` | radio | Active, Inactive |  |
| `cmntyProtIpv46` | radio | Active, Inactive |  |
| `cmntyProtIpv47` | radio | Active, Inactive |  |
| `cmntyProtIpv48` | radio | Active, Inactive |  |
| `cmntyProtIpv49` | radio | Active, Inactive |  |
| `cmntyProtIpv6` | hidden |  |  |
| `cmntyProtIpv6#10` | hidden |  |  |
| `cmntyProtIpv6#2` | hidden |  |  |
| `cmntyProtIpv6#3` | hidden |  |  |
| `cmntyProtIpv6#4` | hidden |  |  |
| `cmntyProtIpv6#5` | hidden |  |  |
| `cmntyProtIpv6#6` | hidden |  |  |
| `cmntyProtIpv6#7` | hidden |  |  |
| `cmntyProtIpv6#8` | hidden |  |  |
| `cmntyProtIpv6#9` | hidden |  |  |
| `cmntyProtIpv61` | radio | Active, Inactive |  |
| `cmntyProtIpv610` | radio | Active, Inactive |  |
| `cmntyProtIpv62` | radio | Active, Inactive |  |
| `cmntyProtIpv63` | radio | Active, Inactive |  |
| `cmntyProtIpv64` | radio | Active, Inactive |  |
| `cmntyProtIpv65` | radio | Active, Inactive |  |
| `cmntyProtIpv66` | radio | Active, Inactive |  |
| `cmntyProtIpv67` | radio | Active, Inactive |  |
| `cmntyProtIpv68` | radio | Active, Inactive |  |
| `cmntyProtIpv69` | radio | Active, Inactive |  |
| `snmp` | radio | Active, Inactive |  |
| `snmpRemoteSet` | radio | Off, On |  |
| `snmpTransportIpv4` | radio | Active, Inactive |  |
| `snmpTransportIpv6` | radio | Active, Inactive |  |
| `snmpV1TrapVersion` | radio | Active, Inactive |  |
| `snmpV2TrapVersion` | radio | Active, Inactive |  |
| `snmpVersion` | radio | Active, Inactive |  |

Labels shown: Community / 1; Community / 10; Community / 2; Community / 3; Community / 4; Community / 5; Community / 6; Community / 7; Community / 8; Community / 9; Community / IPv6; Community / No.; Protocol / IPv4; Protocol / IPv6; SNMP; SNMPv1,v2 Setting / Permit Settings by SNMPv1 and v2; SNMPv1,v2 Setting / SNMPv1 Trap Communication; SNMPv1,v2 Setting / SNMPv1,v2 Function; SNMPv1,v2 Setting / SNMPv2 Trap Communication


### `websys/netw/getSnmpV3.cgi` – SNMPv3

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setSnmpV3.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `snmp` | radio | Active, Inactive |  |
| `snmpAuthType` | select | MD5, SHA1 |  |
| `snmpEncryptType` | radio | AES128, DES |  |
| `snmpPriv` | radio | Encryption Only, Encryption/Cleartext |  |
| `snmpTransportIpv4` | radio | Active, Inactive |  |
| `snmpTransportIpv6` | radio | Active, Inactive |  |
| `snmpV3TrapVersion` | radio | Active, Inactive |  |
| `snmpVersion` | radio | Active, Inactive |  |
| `v3TrapAccount` | text |  |  |
| `v3TrapAccount#2` | text |  |  |
| `v3TrapAccount#3` | text |  |  |
| `v3TrapAccount#4` | text |  |  |
| `v3TrapAccount#5` | text |  |  |
| `v3TrapIpv4Addr` | text |  |  |
| `v3TrapIpv4Addr#2` | text |  |  |
| `v3TrapIpv4Addr#3` | text |  |  |
| `v3TrapIpv4Addr#4` | text |  |  |
| `v3TrapIpv4Addr#5` | text |  |  |
| `v3TrapIpv6Addr` | text |  |  |
| `v3TrapIpv6Addr#2` | text |  |  |
| `v3TrapIpv6Addr#3` | text |  |  |
| `v3TrapIpv6Addr#4` | text |  |  |
| `v3TrapIpv6Addr#5` | text |  |  |
| `v3TrapProtoIpv4` | hidden |  |  |
| `v3TrapProtoIpv4#2` | hidden |  |  |
| `v3TrapProtoIpv4#3` | hidden |  |  |
| `v3TrapProtoIpv4#4` | hidden |  |  |
| `v3TrapProtoIpv4#5` | hidden |  |  |
| `v3TrapProtoIpv41` | radio | Active, Inactive |  |
| `v3TrapProtoIpv42` | radio | Active, Inactive |  |
| `v3TrapProtoIpv43` | radio | Active, Inactive |  |
| `v3TrapProtoIpv44` | radio | Active, Inactive |  |
| `v3TrapProtoIpv45` | radio | Active, Inactive |  |
| `v3TrapProtoIpv6` | hidden |  |  |
| `v3TrapProtoIpv6#2` | hidden |  |  |
| `v3TrapProtoIpv6#3` | hidden |  |  |
| `v3TrapProtoIpv6#4` | hidden |  |  |
| `v3TrapProtoIpv6#5` | hidden |  |  |
| `v3TrapProtoIpv61` | radio | Active, Inactive |  |
| `v3TrapProtoIpv62` | radio | Active, Inactive |  |
| `v3TrapProtoIpv63` | radio | Active, Inactive |  |
| `v3TrapProtoIpv64` | radio | Active, Inactive |  |
| `v3TrapProtoIpv65` | radio | Active, Inactive |  |
| `v3UserAccess` | select | Not Accessible, read-only |  |
| `v3UserAccess#2` | select | Not Accessible, read-only, read-write, write-only |  |
| `v3UserAccess#3` | select | Not Accessible, read-only, read-write, write-only |  |
| `v3UserAccount` | text |  |  |
| `v3UserAccount#2` | hidden |  |  |
| `v3UserAccount#3` | hidden |  |  |
| `v3UserAuthPasswd` | hidden |  |  |
| `v3UserAuthPasswd#2` | hidden |  |  |
| `v3UserAuthPasswd#3` | hidden |  |  |
| `v3UserAuthPasswd_edit` | password |  |  |
| `v3UserAuthPasswd_edit#2` | hidden |  |  |
| `v3UserAuthPasswd_edit#3` | hidden |  |  |
| `v3UserPrivPasswd` | hidden |  |  |
| `v3UserPrivPasswd#2` | hidden |  |  |
| `v3UserPrivPasswd#3` | hidden |  |  |
| `v3UserPrivPasswd_edit` | password |  |  |
| `v3UserPrivPasswd_edit#2` | hidden |  |  |
| `v3UserPrivPasswd_edit#3` | hidden |  |  |
| `v3UserType` | hidden |  |  |
| `v3UserType#2` | hidden |  |  |
| `v3UserType#3` | hidden |  |  |

Labels shown: Account(Administrator) / Access Type(Administrator); Account(Machine Administrator) / Access Type(Machine Administrator); Account(Network Administrator) / Access Type(Network Administrator); Account(User) / Access Type(User); Account(User) / Account Name(User); Account(User) / Authentication Password(User); Account(User) / Encryption Password(User); Protocol / IPv4; Protocol / IPv6; SNMP; SNMPv3 Setting / Authentication Algorithm; SNMPv3 Setting / Context Name; SNMPv3 Setting / Encryption Algorithm; SNMPv3 Setting / Permit SNMPv3 Communication; SNMPv3 Setting / SNMPv3 Function; SNMPv3 Setting / SNMPv3 Trap Communication; SNMPv3 Trap Communication Setting / 1; SNMPv3 Trap Communication Setting / 2; SNMPv3 Trap Communication Setting / 3; SNMPv3 Trap Communication Setting / 4; SNMPv3 Trap Communication Setting / 5; SNMPv3 Trap Communication Setting / IPv6; SNMPv3 Trap Communication Setting / No.


### `websys/netw/getSsdp.cgi` – SSDP

Models: IM C3000, MP C3003 · saves to: `setSsdp.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `ssdp` | radio | Active, Inactive |  |
| `ssdpProfileLimit` | text |  |  |
| `ssdpTTL` | text |  |  |

Labels shown: Profile Expires; SSDP; TTL; UUID


### `websys/netw/getSysLog.cgi` – System Log

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setSysLog.cgi`


### `websys/netw/getTcp.cgi` – IPv4

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setTcp.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `ddnsAvailable` | radio | Active, Inactive |  |
| `dhcpAvailable` | radio | Active, Inactive |  |
| `dhcpDnsServerSelect` | radio | Auto-Obtain (DHCP), Specify |  |
| `dhcpDomainNameSelect` | radio | Auto-Obtain (DHCP), Specify |  |
| `diprint` | radio | Active, Inactive |  |
| `diprintTimeOut` | text |  | IM C3000, SP C360SNw |
| `dnsServers` | text |  |  |
| `dnsServers#2` | text |  |  |
| `dnsServers#3` | text |  |  |
| `dnsServers#4` | text |  |  |
| `ftp` | radio | Active, Inactive |  |
| `hostName` | text |  |  |
| `hpp` | radio | Active, Inactive | IM C3000, MP C3003 |
| `ipp` | radio | Active, Inactive |  |
| `ippTimeOut` | text |  |  |
| `llmnr` | radio | Active, Inactive |  |
| `lpr` | radio | Active, Inactive |  |
| `nvDefaultGateway` | text |  |  |
| `nvDomainName` | text |  |  |
| `nvIpAddress` | text |  |  |
| `nvScopeID` | text |  |  |
| `nvSubnetMask` | text |  |  |
| `nvWinsServers` | text |  | IM C3000, MP C3003 |
| `nvWinsServers#2` | text |  | IM C3000, MP C3003 |
| `rsh` | radio | Active, Inactive |  |
| `sftp` | radio | Active, Inactive | MP C3003 |
| `winsAvailable` | radio | Active, Inactive | IM C3000, MP C3003 |
| `wsDeviceAvailable` | radio | Active, Inactive |  |
| `wsEncrypt` | radio | Active, Inactive |  |
| `wsPrinterAvailable` | radio | Active, Inactive |  |
| `wsScannerAvailable` | radio | Active, Inactive | IM C3000, MP C3003 |

Labels shown: Auto-Obtain (DHCP) / DNS Server1(DHCP); Auto-Obtain (DHCP) / DNS Server2(DHCP); Auto-Obtain (DHCP) / DNS Server3; Ethernet + Wireless LAN / DDNS; Ethernet + Wireless LAN / DHCP; Ethernet + Wireless LAN / DNS Server; Ethernet + Wireless LAN / Default Gateway Address *; Ethernet + Wireless LAN / Domain Name; Ethernet + Wireless LAN / Host Name; Ethernet + Wireless LAN / IPv4 Address *; Ethernet + Wireless LAN / LLMNR; Ethernet + Wireless LAN / Primary WINS Server *; Ethernet + Wireless LAN / Scope ID *; Ethernet + Wireless LAN / Secondary WINS Server *; Ethernet + Wireless LAN / Specify; Ethernet + Wireless LAN / Subnet Mask *; Ethernet + Wireless LAN / WINS; Ethernet / DDNS; Ethernet / DHCP; Ethernet / DNS Server; Ethernet / Default Gateway Address *; Ethernet / Domain Name; Ethernet / Host Name; Ethernet / IPv4 Address *; Ethernet / LLMNR; Ethernet / Primary WINS Server *; Ethernet / Scope ID *; Ethernet / Secondary WINS Server *; Ethernet / Specify; Ethernet / Subnet Mask *; Ethernet / WINS; Specify / DIPRINT; Specify / DIPRINT Timeout Period; Specify / DNS Server1; Specify / DNS Server2; Specify / DNS Server3; Specify / FTP; Specify / IPP; Specify / LPR; Specify / RHPP; Specify / RSH/RCP; Specify / WSD (Device); Specify / WSD (Encrypted Communication of Device); Specify / WSD (Printer); Specify / WSD (Printer)/IPP Timeout; Specify / WSD (Scanner); Specify / sftp; Values in parentheses( ) indicate current operating parameters. / IPv4; localdomain / DDNS; localdomain / DNS Server; localdomain / Default Gateway Address *; localdomain / IPv4 Address *; localdomain / LLMNR; localdomain / Scope ID *; localdomain / Specify; localdomain / Subnet Mask *


### `websys/netw/getTcpIpV6.cgi` – IPv6

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setTcpIpV6.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `ddnsAvailable` | radio | Active, Inactive |  |
| `dhcpDnsServerSelectList` | radio | Auto-Obtain (DHCP), Specify | IM C3000, MP C3003 |
| `dhcpv6` | radio | Active, Inactive | IM C3000, MP C3003 |
| `dhcpv6Mode` | select | DHCPv6, DHCPv6-lite, Router | IM C3000, MP C3003 |
| `diprint` | radio | Active, Inactive |  |
| `diprintTimeOut` | text |  | IM C3000, SP C360SNw |
| `dnsServers` | text |  |  |
| `dnsServers#2` | text |  |  |
| `dnsServers#3` | text |  |  |
| `dnsServers#4` | text |  | IM C3000, MP C3003 |
| `ftp` | radio | Active, Inactive |  |
| `hostName` | text |  |  |
| `hpp` | radio | Active, Inactive | IM C3000, MP C3003 |
| `ipp` | radio | Active, Inactive |  |
| `ippTimeOut` | text |  |  |
| `ipv6Protocol` | radio | Active, Inactive |  |
| `llmnr` | radio | Active, Inactive |  |
| `lpr` | radio | Active, Inactive |  |
| `manualAddress` | text |  |  |
| `manualAddressPrefixLen` | text |  |  |
| `nvDefaultGateway` | text |  |  |
| `nvDomainName` | text |  |  |
| `rsh` | radio | Active, Inactive |  |
| `sftp` | radio | Active, Inactive | MP C3003 |
| `stlessAddressAutoSetEnable` | radio | Active, Inactive |  |
| `wsDeviceAvailable` | radio | Active, Inactive |  |
| `wsEncrypt` | radio | Active, Inactive |  |
| `wsPrinterAvailable` | radio | Active, Inactive |  |
| `wsScannerAvailable` | radio | Active, Inactive | IM C3000, MP C3003 |

Labels shown: Auto-Obtain (DHCP) / DNS Server1(DHCP); Auto-Obtain (DHCP) / DNS Server2(DHCP); Auto-Obtain (DHCP) / DNS Server3; DNS Server / DIPRINT; DNS Server / DIPRINT Timeout Period; DNS Server / DNS Server1; DNS Server / DNS Server2; DNS Server / DNS Server3; DNS Server / FTP; DNS Server / IPP; DNS Server / LPR; DNS Server / RSH/RCP; DNS Server / WSD (Device); DNS Server / WSD (Encrypted Communication of Device); DNS Server / WSD (Printer); DNS Server / WSD (Printer)/IPP Timeout; Ethernet + Wireless LAN / Domain Name; Ethernet + Wireless LAN / Host Name; Ethernet + Wireless LAN / Link-local Address; Ethernet / Domain Name; Ethernet / Host Name; Ethernet / Link-local Address; Specify / DHCPv6 Mode; Specify / DIPRINT; Specify / DIPRINT Timeout Period; Specify / DNS Server1; Specify / DNS Server2; Specify / DNS Server3; Specify / DUID; Specify / FTP; Specify / IPP; Specify / LPR; Specify / RHPP; Specify / RSH/RCP; Specify / WSD (Device); Specify / WSD (Encrypted Communication of Device); Specify / WSD (Printer); Specify / WSD (Printer)/IPP Timeout; Specify / WSD (Scanner); Specify / sftp; Stateless Address / DDNS; Stateless Address / DHCPv6; Stateless Address / DHCPv6 Address; Stateless Address / DNS Server; Stateless Address / Default Gateway Address; Stateless Address / LLMNR; Stateless Address / Manual Configuration Address; Stateless Address / Stateless Address; Stateless Address / Stateless Address 1; Stateless Address / Stateless Address 2; Stateless Address / Stateless Address 3; Stateless Address / Stateless Address 4; Stateless Address / Stateless Address 5; Stateless Address / Stateless Address Autoconfiguration; Values in parentheses( ) indicate current operating parameters. / IPv6


### `websys/netw/getWebPage.cgi` – Webpage

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setWebPage.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `helpUrl` | text |  |  |
| `language` | select | English |  |
| `logoutTime` | text |  |  |
| `os` | select | MAC, Windows (Self-extracting file) |  |
| `rebootConfirmed` | hidden |  |  |
| `upnpUrl` | text |  | IM C3000, MP C3003 |
| `url` | text |  |  |
| `url#2` | text |  |  |
| `urlName` | text |  |  |
| `urlName#2` | text |  |  |
| `urlName1DisplayOnTopPage` | radio | Off, On |  |
| `urlName2DisplayOnTopPage` | radio | Off, On |  |
| `webLangs` | select | Brazilian Português, Català, Dansk, Deutsch, English, Español, Français, Greek, Italiano, Japanese, Korean, Magyar, Nederlands, Norsk, Polski, Português, Simplified Chinese, Suomi, Svenska, Traditiona |  |
| `webLangs#2` | select | Brazilian Português, Català, Dansk, Deutsch, English, Español, Français, Greek, Italiano, Japanese, Korean, Magyar, Nederlands, Norsk, Polski, Português, Simplified Chinese, Suomi, Svenska, Traditiona |  |
| `webPersonalHideSet` | radio | Active, Inactive | IM C3000, SP C360SNw |

Labels shown: Enter a URL to display an icon on My Network Places. Clicking the icon jumps to the URL. [Note] The name "My Network Places" will vary according to the operating system. / URL; Once you have downloaded the help file, it is not necessary to access the internet each time to view help messages. Select the format compatible with your operating environment. / Language; Once you have downloaded the help file, it is not necessary to access the internet each time to view help messages. Select the format compatible with your operating environment. / OS; Personal information is hidden from users who are not logged in. Refer to Help for information about which screens are affected by this. / Personal Information Concealment Settings; This setting is applied at the next log in. / Web Image Monitor Auto Logout Settings; URL target of Help [?] (upper right of the screen) / URL; URL1 / Display Name; URL1 / Show on Home Screen; URL1 / URL; URL2 / Display Name; URL2 / Show on Home Screen; URL2 / URL; Webpage Language / Language1; Webpage Language / Language2


### `websys/netw/ipsecGetIPsec.cgi` – IPsec

Models: IM C3000, MP C3003 · saves to: `ipsecSetIPsec.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `enableExcludeHttps` | radio | Active, Inactive |  |
| `enableIPsec` | radio | Active, Inactive |  |
| `rwInfo` | hidden |  |  |
| `userOperation` | hidden |  |  |

Labels shown: Encryption Key Auto Exchange Settings / Address Type; Encryption Key Auto Exchange Settings / Certificate Status; Encryption Key Auto Exchange Settings / Default Settings; Encryption Key Auto Exchange Settings / Settings 1; Encryption Key Auto Exchange Settings / Settings 2; Encryption Key Auto Exchange Settings / Settings 3; Encryption Key Auto Exchange Settings / Settings 4; IPsec / Exclude HTTPS Communication; IPsec / IPsec


### `websys/netw/sshGetSSHConfig.cgi` – ssh

Models: MP C3003 · saves to: `sshSetSSHConfig.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `rwInfo` | hidden |  |  |
| `sshEnable` | radio | Active, Inactive |  |
| `sshEnableCompression` | radio | Active, Inactive |  |
| `sshEncryptSettingStatus_3DES` | checkbox | 3DES |  |
| `sshEncryptSettingStatus_AES128` | checkbox | AES-128 |  |
| `sshEncryptSettingStatus_AES192` | checkbox | AES-192 |  |
| `sshEncryptSettingStatus_AES256` | checkbox | AES-256 |  |
| `sshEncryptSettingStatus_Acrfour` | checkbox | Arcfour |  |
| `sshEncryptSettingStatus_Blowfish` | checkbox | Blowfish |  |
| `sshEncryptSettingStatus_DES` | checkbox | DES |  |
| `sshLoginTimeout` | text |  |  |
| `sshPort` | text |  |  |
| `sshTimeout` | text |  |  |

Labels shown: ssh; ssh Settings / 3DES; ssh Settings / AES-128; ssh Settings / AES-192; ssh Settings / AES-256; ssh Settings / Arcfour; ssh Settings / Blowfish; ssh Settings / Compression Transfer; ssh Settings / Encryption Algorithm; ssh Settings / Login Timeout; ssh Settings / Port Number; ssh Settings / Timeout


### `websys/panelOperateGet.cgi` – Screen Monitoring

Models: MP C3003, SP C360SNw · saves to: `panelOperateSet.cgi`


### `websys/prefsAutoImport/getAutoImport.cgi`

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setAutoImport.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `autoImport` | hidden |  |  |
| `autoImport#2` | select | At Specified Time 1, At Specified Time 1 and 2 |  |
| `autoImportTime1_hh` | hidden |  |  |
| `autoImportTime1_hh#2` | text |  |  |
| `autoImportTime1_mm` | hidden |  |  |
| `autoImportTime1_mm#2` | text |  |  |
| `autoImportTime2_hh` | hidden |  |  |
| `autoImportTime2_hh#2` | text |  |  |
| `autoImportTime2_mm` | hidden |  |  |
| `autoImportTime2_mm#2` | text |  |  |
| `compareFiles` | hidden | Always Import, Do not Import if Same |  |
| `mailNotify` | hidden | Off, On |  |
| `methodName` | hidden |  |  |
| `paramControl` | hidden |  |  |
| `rebootConfirmed` | hidden |  |  |
| `retryCount` | hidden |  |  |
| `retryCount#2` | text |  |  |
| `retryInterval` | hidden |  |  |
| `retryInterval#2` | text |  |  |
| `serverType` | hidden |  |  |
| `serverType#2` | select | Do not Specify, Web Server |  |
| `serverURL` | hidden |  |  |
| `serverURL#2` | text |  |  |
| `serverUserName` | hidden |  |  |
| `serverUserName#2` | text |  |  |
| `timeFormat` | hidden |  |  |
| `wayTo` | hidden |  |  |
| `wimToken#2` | hidden |  |  |

Labels shown: Comparing New File to Last Import File; Email Failure Notification; Encryption Key; Import File From; Number of Retries; Password; Retry Interval; Scheduled Import at Specified Time; Specified Time 1; Specified Time 2; URL; User Name


### `websys/prefsImpExp/getPrefsImpExp.cgi`

Models: IM C3000, SP C360SNw · saves to: `setPrefsImpExp.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `expMachUniqInfo` | radio | Exclude, Include |  |
| `impLogDownload` | radio | Off, On |  |
| `impMachUniqInfo` | radio | Exclude, Include |  |
| `importFile` | file |  |  |
| `methodName` | hidden |  |  |
| `mode` | hidden |  |  |
| `paramControl` | hidden |  |  |
| `passwdKind` | hidden |  |  |
| `rwInfo` | hidden |  |  |
| `wayTo` | hidden |  |  |

Labels shown: Export Device Setting Information / Device Unique Information; Export Device Setting Information / Encryption Key; Import Device Setting Information / Device Unique Information; Import Device Setting Information / Download Import Result File; Import Device Setting Information / Encryption Key; Import Device Setting Information / File to Import; Import Device Setting Information / Import of equipment peculiar information; Import Device Setting Information / On Off; Import/Export Device Setting Information


### `websys/registAdmin/registAdminGet.cgi` – Program/Change Administrator

Models: IM C3000, MP C3003, SP C360SNw · saves to: `registAdminSet.cgi, registAdminSetFlexTemplate.cgi, registAdminSetFlexTemplateDel.cgi, registAdminSetPasswd.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `admin1Selected` | checkbox | Administrator 1 | IM C3000, MP C3003 |
| `admin1Selected#2` | checkbox | Administrator 2 | IM C3000, MP C3003 |
| `admin1Selected#3` | checkbox | Administrator 3 | IM C3000, MP C3003 |
| `admin1Selected#4` | checkbox | Administrator 4 | IM C3000, MP C3003 |
| `admin2Selected` | checkbox | Administrator 1 | IM C3000, MP C3003 |
| `admin2Selected#2` | checkbox | Administrator 2 | IM C3000, MP C3003 |
| `admin2Selected#3` | checkbox | Administrator 3 | IM C3000, MP C3003 |
| `admin2Selected#4` | checkbox | Administrator 4 | IM C3000, MP C3003 |
| `admin3Selected` | checkbox | Administrator 1 | IM C3000, MP C3003 |
| `admin3Selected#2` | checkbox | Administrator 2 | IM C3000, MP C3003 |
| `admin3Selected#3` | checkbox | Administrator 3 | IM C3000, MP C3003 |
| `admin3Selected#4` | checkbox | Administrator 4 | IM C3000, MP C3003 |
| `admin4Selected` | checkbox | Administrator 1 | IM C3000, MP C3003 |
| `admin4Selected#2` | checkbox | Administrator 2 | IM C3000, MP C3003 |
| `admin4Selected#3` | checkbox | Administrator 3 | IM C3000, MP C3003 |
| `admin4Selected#4` | checkbox | Administrator 4 | IM C3000, MP C3003 |
| `buttonKind` | hidden |  | IM C3000 |
| `flexTemplateNumSelected` | hidden |  | IM C3000 |
| `groupName` | hidden |  | IM C3000 |
| `isCheck` | hidden |  | IM C3000 |
| `methodName` | hidden |  |  |
| `paramControl` | hidden |  |  |
| `passwdKind` | hidden |  |  |
| `rwInfo` | hidden |  | IM C3000 |
| `user1Name` | text |  |  |
| `user2Name` | text |  | IM C3000, MP C3003 |
| `user3Name` | text |  | IM C3000, MP C3003 |
| `user4Name` | text |  | IM C3000, MP C3003 |

Labels shown: Administrator 1 / Encryption Password; Administrator 1 / Login Password; Administrator 1 / Login User Name; Administrator 2 / Encryption Password; Administrator 2 / Login Password; Administrator 2 / Login User Name; Administrator 3 / Encryption Password; Administrator 3 / Login Password; Administrator 3 / Login User Name; Administrator 4 / Encryption Password; Administrator 4 / Login Password; Administrator 4 / Login User Name; Administrator User / Encryption Password; Administrator User / Login Password; Administrator User / Login User Name; File Administrator; Machine Administrator; Network Administrator; User Administrator


### `websys/status/configuration.cgi` – Device Info

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  | IM C3000 |

Labels shown: Printer Language / Adobe PDF; Printer Language / Adobe PostScript 3; Printer Language / Automatic Language Switching; Printer Language / Customized PJL; Printer Language / PCL 5c Emulation; Printer Language / PCL XL Emulation; Printer Language / PS 3 Emulation; Printer Language / RPCS; System / Document Server; System / Machine ID; System / Model Name; System / Total Memory; Version / NIB; Version / System; Version / Web Image Monitor


### `websys/status/getUnificationCounter.cgi` – Counter

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setUnificationCounter.cgi`

Labels shown: Copier / B & W Coverage; Copier / Black & White; Copier / Full Color; Copier / Full Color Coverage; Copier / Single Color; Copier / Single Color Coverage; Copier / Two-color; Copier / Two-color Coverage; Fax / B & W Coverage; Fax / Black & White; Fax / Total; Fax Transmission / Total; Other Function(s) / A3/DLT; Other Function(s) / Duplex; Printer / B & W Coverage; Printer / Black & White; Printer / Full Color; Printer / Full Color Coverage; Printer / Single Color; Printer / Single Color Coverage; Printer / Two-color; Printer / Two-color Coverage; Scanner Send / Black & White; Scanner Send / Color; Scanner Send / Full Color; Send/TX Total / Black & White; Send/TX Total / Color; Send/TX Total / Full Color; The total/total counter shows the number of pages printed. The simplex/duplex shows the number of sheets of paper output. / Black & White; The total/total counter shows the number of pages printed. The simplex/duplex shows the number of sheets of paper output. / Full Color; The total/total counter shows the number of pages printed. The simplex/duplex shows the number of sheets of paper output. / Simplex; The total/total counter shows the number of pages printed. The simplex/duplex shows the number of sheets of paper output. / Single Color; The total/total counter shows the number of pages printed. The simplex/duplex shows the number of sheets of paper output. / Total; The total/total counter shows the number of pages printed. The simplex/duplex shows the number of sheets of paper output. / Total Counter; The total/total counter shows the number of pages printed. The simplex/duplex shows the number of sheets of paper output. / Two-color; Total


### `websys/status/getUserCounter.cgi` – Counter per User

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setUserCounter.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `count` | select |  |  |
| `offset` | hidden |  |  |
| `userCounterListPage` | text |  |  |


### `websys/webArch/configList.cgi` – Configuration

Models: IM C3000, MP C3003, SP C360SNw


### `websys/webArch/getRemoteShutdown.cgi`

Models: IM C3000 · saves to: `setRemoteShutdown.cgi`


| Field | Kind | Choices | Models |
|---|---|---|---|
| `accessConf` | hidden |  |  |
| `mode` | select | Normal mode, Override mode |  |

Labels shown: In Normal mode, you can turn the main power off only while the machine is not operating. In Override mode, you can turn the main power off safely only after terminating the current operation. This operation cannot be cancelled. Do you want to continue? / Main Power Off Mode; Main Power Off


### `websys/webArch/getStatus.cgi` – Status

Models: IM C3000, MP C3003, SP C360SNw · saves to: `setStatus.cgi`

Labels shown: Summary / Alert; Summary / Black; Summary / Bypass Tray; Summary / Cyan; Summary / Finisher Shift Tray; Summary / Finisher Upper Tray; Summary / Input Tray; Summary / Internal Tray 1; Summary / Internal Tray 2; Summary / Magenta; Summary / Messages; Summary / Messages1; Summary / Messages2; Summary / Output Tray; Summary / Paper Tray 1; Summary / Paper Tray 2; Summary / Paper Tray 3; Summary / Paper Tray 4; Summary / Standard Tray; Summary / Status; Summary / System; Summary / Toner; Summary / Tray 1; Summary / Tray 2; Summary / Tray 3; Summary / Tray 4; Summary / Waste Toner Bottle; Summary / Yellow


### `websys/webArch/jobList.cgi` – Job

Models: IM C3000, MP C3003, SP C360SNw


### `websys/webArch/linkPage.cgi` – Link Page

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `formId` | hidden |  |  |
| `useHistoryBack` | hidden |  |  |

Labels shown: Favorite / URL1; Favorite / URL2; Link Page


### `websys/webArch/topPage.cgi` – Home

Models: IM C3000, MP C3003, SP C360SNw


| Field | Kind | Choices | Models |
|---|---|---|---|
| `language` | select | English |  |

Labels shown: Summary / Alert; Summary / Comment; Summary / Control Panel; Summary / Device Name; Summary / Host Name; Summary / Input Tray; Summary / Location; Summary / Messages (0item(s)); Summary / Messages (2item(s)); Summary / Output Tray; Summary / System; Summary / Toner; Summary / Waste Toner Bottle

