> **تحديث 27/11/2026:** اتضاف GitHub Actions + Priority/Due/Estimate/Milestones. لو بتبدأ من الصفر، اتبع الدليل الأحدث `docs/00_GITHUB_DESKTOP_STEP_BY_STEP_AR.md` وملف `docs/PHASE1_SCHEDULE.csv`. الدليل أدناه مرجع بديل باستخدام Git commands.

# شرح GitHub خطوة بخطوة — Phase 1

مهم: تجهيز الملفات هنا مش معناه إن الـ Issues أو الـ PRs اتعملت أونلاين. لازم تتعمل فعلًا بحساباتكم.

## أ — يوسف يعمل Repo ويضيف زمايله

1. افتح GitHub واضغط **New repository**.
2. الاسم المقترح `smart-medical-insurance-se`، وخليه **Public** لو سياسة المادة تسمح.
3. اعمل `Create repository` ثم ارفع محتويات فولدر `Smart_Insurance_Phase1` نفسه (مش ZIP) بحيث `app.py` يكون في الجذر.
4. من **Settings → Collaborators / Collaborators and teams → Add people** ادعُ حسابات شريف وأحمد ومحمود. لازم يقبلوا الدعوة.
5. ما ترفعش ملف `data/predictions.db`، وخلّي `.gitignore` موجود.

> لو عندك Repo قديم من مادة ML، الأفضل تعمل Repo منفصل للمادة دي، عشان تاريخ الـ Issues/PRs يبقى واضح.

## ب — اعمل GitHub Project Board

1. افتح صفحة الـ Repo وادخل تبويب **Projects**؛ لو مش ظاهر، افتح GitHub **Projects** من حسابك وأنشئ Project واربطه بالـ Repo.
2. اختار **New project** ثم شكل **Board**.
3. سمّيه `Smart Insurance — Phase 1`.
4. استخدم حالات `Todo`, `In Progress`, `Done`.
5. ارجع للـ Repo → **Issues → New issue** وأنشئ Issues من ملف `docs/ISSUES_TO_CREATE.md`.
6. Assign لعضو الفريق المناسب، واربط كل Issue بالـ Project (في الشريط الجانبي للـ Issue).
7. كلما يبدأ الطالب Issue يغيّر Status إلى `In Progress`، وبعد الـ Merge والمراجعة يحوّله `Done`.

## ج — كل طالب يعمل Feature Branch بنفسه

يحتاج Python وGit مثبتين على جهازه. افتح PowerShell:

```powershell
git clone https://github.com/<YOUR-USERNAME>/smart-medical-insurance-se.git
cd smart-medical-insurance-se
```

استبدل `<YOUR-USERNAME>` باسم صاحب الريبو الحقيقي (مثلاً يوسف). بعد كده الفرع الخاص بكل طالب:

- يوسف: `git switch -c feature/prediction-validation`
- شريف: `git switch -c feature/sqlite-history`
- أحمد: `git switch -c feature/compare-scenarios`
- محمود: `git switch -c feature/stats-dashboard`

لازم **كل واحد يكتب أو يعدّل كود فعلي بنفسه** في ملفات الجزء المسؤول عنه، ويضيف أو يحدّث اختبار، ويشغّل:

```powershell
py -m pip install -r requirements-dev.txt
py -m pytest
```

بعد ما الشغل ينجح:

```powershell
git status
git add .
git commit -m "feat: describe your real code change here"
git push -u origin YOUR-BRANCH-NAME
```

استبدل `YOUR-BRANCH-NAME` باسم الفرع الحقيقي. رسالة الـ Commit لازم تشرح التعديل الحقيقي، مثل:

- `feat(prediction): improve BMI validation messages`
- `feat(history): add CSV export for saved records`
- `test(compare): cover identical and invalid profiles`
- `feat(dashboard): show counts by smoking status`

**ممنوع** تعديل اسم مؤلف الـ Commit عشان نبان إن حد اشتغل وهو ما اشتغلش؛ المعيدة هتراجع المساهمات.

## د — PR وMerge

1. بعد Push، افتح صفحة الـ Repo؛ غالبًا هيظهر **Compare & pull request**.
2. افتح PR من `feature/...` إلى `main`.
3. اكتب Description فيه: "What changed?", "How tested?", ورابط الـ Issue (مثلاً `Closes #7`).
4. اطلب Review من زميل مختلف. الزميل يراجع ويكتب تعليق حقيقي.
5. بعد نجاح الاختبارات ومراجعة التعديلات، اعملوا **Merge pull request**.
6. اقفلوا الـ Issue بعد ما تتأكدوا إن الخاصية شغالة، وحوّلوه Done.

## هـ — تجهيز المناقشة

لازم تقدروا تفتحوا في نفس الجلسة:

- رابط Repo
- GitHub Projects Board
- قائمة Issues، عليها Assignees وحالات مختلفة وقت العمل
- أربعة PRs حقيقية على الأقل (واحد من كل طالب)
- Commits فعلية من كل حساب، مع شرح الشخص للي عمله
- تطبيق Python شغال بأربع Tabs

لا تقدموا الـ ZIP على إنه دليل إن التاريخ ده اتعمل. فيه خطوات حسابية/تعاونية لسه لازم تنفيذها على GitHub.
