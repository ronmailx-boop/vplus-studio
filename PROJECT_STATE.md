# Project State - Vplus Studio

## Overview
דף נחיתה (Landing Page) עבור Vplus Studio - סטודיו פיתוח אפליקציות מובייל.
המטרה: עמידה בדרישות אימות "Organization" של Google Play, מתארח ב-GitHub Pages.
כתובת האתר: https://vplusstudio.app (+ www) דרך Cloudflare Workers; גם https://vplus-studio.ronmailx.workers.dev. GitHub Pages נשאר במקביל: https://ronmailx-boop.github.io/vplus-studio/

## Tasks
- [x] יצירת `index.html` - עמוד נחיתה עצמאי (HTML + CSS מוטמע), עיצוב כהה (Dark Theme), Mobile-First.
  - Header עם שם המותג "Vplus Studio".
  - Hero Section עם כותרת טכנולוגית ותת-כותרת.
  - Contact Section עם קישור mailto ל-vplusstudio.app@gmail.com.
  - Footer עם שורת זכויות יוצרים © 2026 Vplus Studio.
- [x] הסרת שם פרטי (Ron Lupovich) משורת הזכויות בפוטר, לבקשת המשתמש.
- [x] שילוב לוגו מותג (SVG שסופק ע"י המשתמש) בהדר - כיום משתמש בגרסת ה-`wordmark-dark` (טקסט לבן) ישירות על רקע ההדר הכהה, ללא badge (הוסר לאחר יצירת גרסת ה-dark).
- [x] הפיכת האתר לדו-לשוני (אנגלית/עברית):
  - **אנגלית היא ברירת המחדל** (`lang="en"`, `dir="ltr"`).
  - כפתור החלפת שפה בהדר (מחליף טקסט, `lang`, `dir` בזמן אמת ללא רענון).
  - שמירת בחירת השפה ב-`localStorage`.
- [x] הוספת PWA Manifest ואייקוני אפליקציה להתקנה דרך Chrome באנדרואיד:
  - `manifest.json` עם `display: standalone`, צבעי מותג, ואייקונים.
  - אייקון מרובע בעיצוב "V+" על גרדיאנט המותג, ב-192px/512px, כולל גרסת `maskable`.
  - `<link rel="manifest">`, `theme-color`, ו-favicon ב-`index.html`.
- [x] מסמכים משפטיים (`docs/legal/`) - נוצרו כטיוטות ראשוניות עם placeholders: privacy-policy, terms-of-service, cookie-policy, accessibility-statement (עברית פורמלית).
- [x] עדכון חלקי של ה-placeholders במסמכים המשפטיים (10.10.2026): תאריך "עדכון אחרון" מולא (10/10/2026) בכל 8 הקבצים (עברית+אנגלית), כתובת האתר מולאה כ-vplusstudio.app, גיל ילדים הוגדר כ-13, וסעיפי "ספקי שירות"/"מגבלות נגישות ידועות"/"כלי אנליטיקס עתידיים" הוחלפו מהערות-placeholder למשפטים אמיתיים התואמים את המצב הנוכחי (אין שימוש בספקי צד ג'/אנליטיקס כרגע). קבצי ה-HTML נוצרו מחדש מה-Markdown בהתאם.
- [ ] placeholders שנותרו **במכוון** (תלויים במידע עסקי שעדיין לא קיים): שם עסק/חברה, מספר עוסק/ח.פ., כתובת, סמכות שיפוט/מחוז, שם+טלפון רכז נגישות, פירוט איסוף מידע ספציפי לכל אפליקציה - **ממתין** לרישום עוסק פטור (ראה Decisions).
- [x] תרגום מסמכי docs/legal לאנגלית - נוצרו תחת `docs/legal/en/` (אותם שמות קבצים, תוכן זהה במבנה, placeholders תואמים).
- [x] קישור מסמכי docs/legal (עברית + אנגלית) מתוך footer האתר - נוצרו עמודי HTML מעוצבים (`assets/legal.css`) לכל מסמך, וה-footer מקשר לגרסה המתאימה לפי השפה הנבחרת (מתעדכן דינמית עם מתג השפה).
- [x] פריסה ל-Cloudflare Workers בדומיין הראשי `vplusstudio.app` + `www` (לפי הסעיף ב-CLAUDE.md): `wrangler.jsonc`, `.assetsignore` (כולל `*.md`), `.github/workflows/deploy-cloudflare.yml`.
- [x] API Token `vplus-studio-deploy` (Edit Cloudflare Workers, Specific zone vplusstudio.app) נוסף כ-Secret `CLOUDFLARE_API_TOKEN`. פריסה ראשונה הצליחה 1.10.2026 (run 36843268330): בלוג `vplus-studio.ronmailx.workers.dev`, `vplusstudio.app` ו-`www.vplusstudio.app` (custom domain). מפתח עם Specific zone מספיק גם לדומיין הראשי.
- [x] בדיקה בטלפון של שלוש הכתובות — עובדות (1.10.2026).
- [x] דף אתרי דמו `demos.html` (נגיש גם ב-`/demos`): דו-לשוני, אותו עיצוב, כרטיס לכל אתר דמו עם "צפה באתר" ו-"נסה את לוח הניהול", אזור "איך זה עובד" ו-CTA למייל. בדף הבית: קישור "Demos / אתרי דמו" בתפריט ואזור "אתרי דמו" עם 2 הכרטיסים הראשונים + כפתור לכל הדמואים (9.10.2026).
  - הרשימה בקובץ אחד: `assets/demos.json` (שם, סוג עסק, תיאור en/he, קישור, קישור ללוח, תמונה, תגיות). **דמו חדש = עוד רשומה בקובץ.** הכרטיסים נבנים ב-`assets/demos.js` (textContent בלבד), עיצוב ב-`assets/demos.css`.
  - בתפריט של `demos.html` יש קישור "Home / דף הבית" חזרה לדף הבית (בנוסף ללוגו).
  - הדמו הראשון: folio1 (סטודיו אור) – https://folio1.vplusstudio.app, הריפו `ronmailx-boop/folio1`.
  - הדמו השני: folio2 (נוגה – קליניקה לקוסמטיקה) – https://folio2.vplusstudio.app, הריפו `ronmailx-boop/folio2` (9.10.2026).
- [ ] לעדכן את כתובת האתר ב-Google Play Console ל-https://vplusstudio.app (אחרי שעובד).
- [ ] בדיקת התאמה סופית מול דרישות Google Play Organization Verification.
- [x] **עדכון מסמכי פרטיות ועוגיות (12.11.2026, he+en, .md+.html):** נוסף Cloudflare Web Analytics (פעיל בכל ה-zone, בלי עוגיות) ואחסון אצל Cloudflare + GitHub Pages; ה-PLACEHOLDER של פירוט האפליקציות הוחלף בהפניה למדיניות הייעודית של כל אפליקציה ב-Google Play; תאריך עדכון 12/11/2026. ה-HTML עודכן ידנית במקביל ל-Markdown (אין סקריפט יצירה בריפו).

## Files Changed
- `index.html` - עמוד הנחיתה המלא (דו-לשוני, לוגו, PWA meta tags).
- `assets/logo.svg` - לוגו המותג (Wordmark) המוצג בהדר.
- `icons/icon.svg`, `icons/icon-maskable.svg` - מקורות SVG לאייקון האפליקציה (רגיל ו-maskable).
- `icons/icon-192.png`, `icons/icon-512.png`, `icons/icon-maskable-192.png`, `icons/icon-maskable-512.png` - אייקוני PNG מוכנים ל-PWA/Android.
- `manifest.json` - Web App Manifest להתקנת האתר כאפליקציה.
- `docs/legal/privacy-policy.md`, `docs/legal/terms-of-service.md`, `docs/legal/cookie-policy.md`, `docs/legal/accessibility-statement.md` - טיוטות מסמכים משפטיים בעברית פורמלית, עם placeholders להשלמה.
- `docs/legal/en/*.md` - תרגום אנגלי מלא לכל 4 המסמכים הנ"ל (אותו מבנה ו-placeholders).
- `docs/legal/*.html`, `docs/legal/en/*.html` - עמודי HTML מעוצבים (Dark Theme, RTL/LTR) שנוצרו מתוך ה-Markdown, עם קישור חזרה לעמוד הבית.
- `assets/legal.css` - עיצוב משותף לעמודי המסמכים המשפטיים.
- `assets/vplus-studio-wordmark-light.svg`, `assets/vplus-studio-wordmark-dark.svg` - שתי גרסאות של לוגו ה-Wordmark: light (טקסט כהה, לרקע בהיר - זהה ל-`assets/logo.svg`) ו-dark (טקסט לבן, לרקע כהה - מתאים לשימוש ישיר בהדר האתר הכהה בלי badge).
- `assets/site.css` - העיצוב המשותף (הועבר כמו שהוא מה-`<style>` שהיה בתוך `index.html`), משמש את `index.html` ואת `demos.html`.
- `demos.html` - דף אתרי הדמו.
- `assets/demos.json`, `assets/demos.js`, `assets/demos.css` - רשימת הדמואים, רינדור הכרטיסים ועיצובם.
- `PROJECT_STATE.md` - קובץ זיכרון והמשכיות.

## Decisions
- צבעים: רקע `#1E1B3A`, אקסנטים `#7c4ddb` (סגול) ו-`#0d9488`/`#5eead4` (טיל).
- פונט: Inter (Google Fonts) עם נפילה ל-system fonts.
- ללא frameworks חיצוניים (HTML/CSS/JS טהורים בלבד, ה-JS מוגבל למתג השפה).
- דו-לשוניות מנוהלת דרך אובייקט תרגומים ב-JS + `data-i18n` attributes; אין תלות בספרייה חיצונית.
- הדר האתר משתמש ב-`assets/vplus-studio-wordmark-dark.svg` (טקסט לבן) ישירות על הרקע הכהה - קריא בלי צורך ב-badge.
- **תוקן באג גלילה אופקית (horizontal scroll) במובייל צר** (בדקתי בפועל 280-360px): הגורם היה כפתור המייל בסקשן Contact (`.email-link`) - כתובת המייל היא מחרוזת ארוכה בלי רווחים שלא יכלה להיגלל לשורה חדשה, מה שאילץ רוחב מינימלי גדול מרוחב המסך. תוקן עם `overflow-wrap: anywhere` ו-`max-width: 100%`. כמו כן נוסף breakpoint ב-400px שמערים את ההדר (לוגו מעל, ניווט מתחת) במסכים צרים מאוד.
- קבצי ה-`.html` תחת `docs/legal/` נוצרים אוטומטית מתוך קבצי ה-`.md` (המקור האמיתי/single source of truth) - **אין לערוך את ה-HTML ישירות**; יש לערוך את ה-Markdown ואז ליצור מחדש את ה-HTML התואם.
- כל שינוי עובר בזרימה: יצירת/עדכון קבצים → commit ב-branch → PR → merge ל-`main` (לבקשת המשתמש, כל השינויים מוזגים ישירות).
- GitHub Pages בנוי מ-`main` ("Deploy from a branch") - כל merge מפעיל build אוטומטי.
- **סטטוס עסקי (עודכן 14.10.2026):** נרשם בהצלחה כ**עוסק פטור**. פרטים רשמיים (מאישור רשות המסים, תאריך רישום 01/10/2026):
  - שם אישי ומספר עוסק: פרטיים - **הוסרו מהריפו ומהמסמכים המשפטיים לבקשת המשתמש (21.10.2026)**; קיימים רק באישור עוסק הפטור שבידי המשתמש. במדיניות הפרטיות (he+en) מופיע כגורם אחראי רק "Vplus Studio".
  - כתובת מדויקת: פרטית (לא מתפרסמת). באתר מופיע רק "ישראל" (גם העיר הוסרה ב-21.10.2026) - **לבקשת המשתמש, הכתובת המלאה (רחוב/מספר דירה) הוסרה** ממדיניות הפרטיות מטעמי פרטיות (14.10.2026), גם מה-.md/.html וגם מה-PROJECT_STATE (לא נשמרת כאן בטקסט מלא כדי לא לחשוף אותה בריפו הציבורי). שם הרחוב/מס' הדירה קיימים רק באישור עוסק הפטור המקורי שבידי המשתמש.
  - ממונה אזורי: מע"מ תל אביב 2
  - פרטים אלו מולאו במדיניות הפרטיות (`privacy-policy.md`, he+en). סמכות השיפוט בתנאי השימוש (`terms-of-service.md`) מולאה בהתאם כ-"תל אביב-יפו". **השם האישי לא מופיע באתר בכלל** - לא ב-footer ולא במסמכים המשפטיים (לבקשת המשתמש).
  - **שורת הטלפון של רכז הנגישות הוסרה לגמרי** (14.10.2026, לבקשת המשתמש - מספר טלפון הוא מידע פרטי): נשאר רק דוא"ל כערוץ פנייה, מספיק מבחינה חוקית (אין חובה נוקשה לטלפון, רק המלצה). עדיין פתוח: פירוט איסוף מידע ספציפי לכל אפליקציה (כרגע אין אפליקציות חיות ב-Google Play).
  - בהתאם לרישום, ניתן כעת לשקול פתיחת חשבון מפתח ב-Google Play Console כ-"Organization" (קודם הומלץ "Individual" בהיעדר עוסק רשום).

## Current Focus
**1.1.2027:** מדיניות הפרטיות של Kosmofile (עברית, אנגלית, רוסית) ב-`kosmofile/`, כתובת: https://vplusstudio.app/kosmofile/privacy (`#he`, `#en`, `#ru`; אחרת לפי שפת הדפדפן, בלי תפריט שפות, לבקשת Ron). המקור הוא קובצי `privacy-*.md`; אחרי שינוי מריצים `python3 kosmofile/build.py`. הטקסט והכתובת אושרו על ידי Ron. **2.1.2027:** "מספר הניסיונות של Pro" הוחלף ב"האם קנית את Pro" (Pro פתוח ל-30 יום), באישור Ron.

**12.11.2026:** מסמכי הפרטיות והעוגיות עודכנו בענף `ccr-50de114d-jprvs6` (Web Analytics, אחסון, בלי PLACEHOLDER). אחרי המיזוג: לבדוק בטלפון את `/docs/legal/privacy-policy.html` ואת הגרסה האנגלית.

**עדכון 14.10.2026:** מולאו ב-`docs/legal/` (he+en, .md+.html): שם העסק/חברה, מספר עוסק, כתובת (privacy-policy), וסמכות השיפוט (terms-of-service), לפי אישור עוסק פטור שהתקבל. נותרו פתוחים רק טלפון רכז הנגישות ופירוט נתוני אפליקציות (ראו Decisions).

**עדכון 10.10.2026 (ב):** כתובת המייל הציבורית הוחלפה מ-`vplus.studio.apps@gmail.com` ל-**`vplusstudio.app@gmail.com`** (חשבון Gmail ייעודי חדש) - עודכן בכל האתר (index.html, demos.html, כל קישורי mailto וטקסט מוצג) ובכל 8 המסמכים המשפטיים (he+en, .md וה-.html שנוצר מהם).

**עדכון 10.10.2026:** לבקשת המשתמש, **הוסר אזור הדמואים וקישור "Demos" מדף הבית** (`index.html`) — חזרה למבנה הקלאסי (Hero → About → Contact → Footer, ללא אזכור דמואים). דף `demos.html` עצמו, האתרים דמו עצמם (folio1, folio2) וכל קבצי ה-`assets/demos.*` **לא נגעו בהם כלל** - דף הדמואים ממשיך להיות נגיש ישירות ב-`/demos`, רק לא מקושר/מוצג מדף הבית.

**עדכון 9.10.2026:** נוסף דף אתרי הדמו (`demos.html`) ואזור דמואים בדף הבית. להוספת דמו: רשומה חדשה ב-`assets/demos.json`.

הושלם: index.html מלא, לוגו מותג, דו-לשוניות (אנגלית כברירת מחדל + מתג עברית), PWA manifest + אייקונים להתקנה באנדרואיד, 4 מסמכי docs/legal בעברית ובאנגלית עם placeholders, עמודי HTML מעוצבים לכל מסמך, וקישורי footer דו-לשוניים אליהם.
הצעד הבא (אם יתבקש): להשלים את ה-placeholders במסמכים המשפטיים (עברית + אנגלית, וכן ה-.md וה-.html המתאימים) מול המשתמש לאחר רישום כעוסק פטור.
