# دليل التنفيذ حرفيًا — GitHub Desktop (الأبسط للمبتدئين)

**الخطوات دي محتاجة أربعة حسابات GitHub حقيقية، وجهاز كل طالب، ومشاركة حقيقية.**

## قبل البداية

- يوسف + شريف + أحمد + محمود: يعمل كل واحد حساب GitHub، ويثبت [GitHub Desktop](https://desktop.github.com/) و[VS Code](https://code.visualstudio.com/) وPython 3.11.
- كل واحد يفتح GitHub Desktop → File → Options/Preferences → Accounts → Sign in (حسب الإصدار)، ويسجل **بحسابه هو**.
- احتفظوا بملف ZIP المحدث؛ **لا ترفعوا ZIP وحده للـ Repo**.

## (1) يوسف فقط — اعمل Repository جديد

1. افتح https://github.com/new وسجّل دخول.
2. Repository name = `smart-medical-insurance-se`.
3. اختار **Public** إذا سياسة الكورس تسمح، واختر **Add a README file** لتسهيل الـ Clone.
4. اضغط **Create repository**.
5. افتح **GitHub Desktop → File → Clone repository** ثم اختار repo الجديد واضغط **Clone**.
6. من Windows Explorer فك ZIP وخش فولدر `Smart_Insurance_Phase1` الداخلي. **انسخ كل ما بداخله** (بما فيه فولدر `.github` وملف `.gitignore`) إلى فولدر الـ Clone. وافق على استبدال README الفارغ.
7. تأكد إن `app.py` و`requirements.txt` وفولدر `.github` جنب بعض في جذر الـ Repo، وليس داخل فولدر إضافي. **لا تنسخ فولدر `.git` ولا ملفات `data/*.db`**.
8. ارجع GitHub Desktop: في Summary اكتب `chore: add Phase 1 baseline and Python CI tests` ثم **Commit to main** وبعدها **Push origin**.
9. افتح repo من المتصفح. تأكد إن `.github/workflows/python-tests.yml` ظاهر وإن تبويب **Actions** فيه Workflow؛ أول تشغيل لازم يطلع ✅ أخضر (أو افحص سبب الفشل وأصلحه).
10. من Settings → Collaborators / Collaborators and teams → Add people، أضف الحسابات الحقيقية لشريف وأحمد ومحمود. كل واحد لازم يقبل الدعوة.

> وجود commit أولي من يوسف فقط طبيعي: ده رفع الـ Baseline. باقي الأعضاء لازم يعملوا إضافاتهم الحقيقية بعده، في branches مختلفة.

## (2) يوسف + الفريق — اعملوا GitHub Project Board فعلي

1. من GitHub اضغط صورة الحساب → **Your profile → Projects → New project** → **Start from scratch → Board**.
2. Project name: `Smart Insurance — Phase 1`.
3. استخدموا Status = `Todo`, `In Progress`, `Done`. لو الاختيارات مختلفة عدلوها من إعدادات Status.
4. اعملوا **Table view** بجانب Board لو محتاجين تعديل الحقول بسهولة.
5. في Table view عند أقصى يمين الجدول اضغط **+ Add field / New field** وأضف:
   - `Priority` → **Single select**: High, Medium, Low.
   - `Estimate (hours)` → **Number** (المدة المتوقعة بالساعات).
   - `Due date` → **Date**.
6. من repo → Issues → **Milestones → New milestone**، أنشئوا:
   - `M1 - Demo and CI baseline`، due **2026-11-28**.
   - `M2 - Reviewed team features and discussion`، due **2026-11-30**.
   **لو معاد لابكم قبل المواعيد المقترحة، قدّموا المواعيد بدل ما تشتغلوا بعد المناقشة.**
7. أنشئوا الـ Issues من `docs/ISSUE_CARDS_AR.md` بحد أدنى: 1 Setup، 1 CI، 4 Feature، 1 Integration، 1 Demo، وواحدة فعلية لتتبع Bug/Problem.
8. افتح كل Issue واعمل **Assign** لعضو واحد (أو الكل للمهمة المشتركة)، واختار **Projects** ثم اسم البورد، واختار **Milestone** المناسب.
9. من جدول Project اكتب لكل Issue قيمة Priority وEstimate (hours) وDue date طبقًا لملف `docs/PHASE1_SCHEDULE.csv`، واضبط Status=Todo.
10. وقت الشغل صاحب المهمة ينقلها لـ In Progress، وبعد الـ PR والاختبارات ينقلها Done. لا تخلّوا كل المهام Done قبل ما تشتغلوا.

**ملحوظة:** أسماء أعضاء الفريق كنص في CSV لا تعيّن Assignees تلقائيًا. لازم تختاروا GitHub usernames الحقيقية داخل الـ Issue.

## (3) الثلاثة — Clone المشروع بعد قبول الدعوة

شريف وأحمد ومحمود كل واحد من جهازه:
1. افتح GitHub Desktop → **File → Clone repository** → اختار `smart-medical-insurance-se` → Clone.
2. في GitHub Desktop اضغط **Fetch origin / Pull origin** عشان تكون على آخر نسخة من `main`.
3. من **Current branch → New branch** اكتب اسم الفرع الخاص بيك بالجدول أدناه، واتأكد إنه اتعمل من `main`.
4. اضغط **Open in Visual Studio Code** وعدّل الكود الخاص بيك فقط، ومعاه اختبار في `tests/`.
5. افتح PowerShell داخل فولدر المشروع وشغّل:
   ```powershell
   py -m pip install -r requirements-dev.txt
   py -m pytest -q
   ```
6. في GitHub Desktop: اكتب Summary حقيقي يوضح التعديل → **Commit to [your branch]** → **Publish branch / Push origin**.
7. اضغط **Create Pull Request**، وافتحه من المتصفح، Base = `main`، Compare = فرعك.
8. اكتب `Closes #N` مع استبدال `N` برقم الـ Issue الفعلي (مش رقم P1-xx من CSV).
9. اطلب Review من زميل آخر، واستنى نتيجة Actions تكون ✅ خضراء. الزميل يراجع Files changed ويعمل **Approve** أو **Request changes** مع تعليق حقيقي.
10. بعد المراجعة، اعملوا **Merge pull request**. لو فيه conflicts حلّوها الأول.
11. ارجع GitHub Desktop وافتح `main` ثم **Pull origin** قبل بدء أي Feature جديد.

| الطالب | Branch | الملفات اللي يعدّلها بنفسه |
| --- | --- | --- |
| يوسف طايع | `feature/prediction-validation` | `insurance_app/predictor.py` + `app.py` + `tests/test_predictor.py` |
| شريف ياسر | `feature/sqlite-history` | `insurance_app/storage.py` + `app.py` + `tests/test_storage.py` |
| أحمد علي | `feature/compare-scenarios` | `insurance_app/comparison.py` + `app.py` + `tests/test_comparison.py` |
| محمود عاطف | `feature/stats-dashboard` | `insurance_app/analytics.py` + `app.py` + `tests/test_analytics.py` |

**مهم:** عدة أشخاص هيعدلوا `app.py`؛ اشتغلوا بالتتابع أو خلّوا صاحب الفرع يسحب آخر `main` قبل التعديل، عشان تقل الـ Conflicts.

## (4) كل الفريق — Review حقيقي ومشاركة في Project Management

- كل فرد يفتح الـ Issue المسؤول عنها ويناقش فيها التقدم أو مشكلة حصلت أو نتيجة الاختبار.
- مثال مراجعات: شريف يراجع PR يوسف؛ أحمد يراجع PR شريف؛ محمود يراجع PR أحمد؛ يوسف يراجع PR محمود.
- لو فيه خطأ، سجّله في Issue مع Steps to reproduce وExpected/Actual، وخليه مفتوح لحد ما يتصلّح (مش لازم تلفّقوا Bug).
- احتفظوا بروابط أربع PRs تم دمجها حقيقي، وأربع مجموعات Commits من الحسابات الأربعة، ومثال CI Run أخضر.

## (5) يوم المناقشة (28 نوفمبر — 3 ديسمبر)

افتحوا التبويبات دي: `Repo / Code`, `Projects / Board`, `Issues`, `Pull requests / Closed`, `Actions`, ونافذة Gradio شغالة. كل شخص لازم يعرف يفتح الفرع والـ Commit والـ PR بتاعه ويشرح تغييره فعليًا.

**قبل عرض التطبيق**: `py app.py` و `http://127.0.0.1:7860`. لا تعتمدوا على روابط `gradio.live` المؤقتة.
