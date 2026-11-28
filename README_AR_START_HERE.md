# ابدأ من هنا — Smart Medical Insurance / Software Engineering Phase 1

**تحديث طبقًا لرسالة م. بسملة: 27 نوفمبر 2026**

**فريق العمل:** يوسف طايع (القائد)، شريف ياسر، أحمد علي، محمود عاطف.

## الهدف من المشروع

تطبيق تعليمي لتقدير المصروفات الطبية السنوية بواسطة موديل Polynomial Regression مدرب سابقًا، مع أربع صفحات: Prediction / History / Compare / Dashboard. لا يستخدم للتسعير الحقيقي ولا يحفظ بيانات مرضى حقيقيين.

## ماذا أُنجز في الملفات؟

- كود Gradio بأربع صفحات؛ نموذج محفوظ وبيانات تدريب تعليمية؛ SQLite؛ Pytest.
- ملف **`.github/workflows/python-tests.yml`** لتشغيل اختبارات تلقائية عند push أو Pull Request. **وجود الملف لا يثبت أنه اشتغل على GitHub: لازم ترفعوه وتشوفوا نتيجة خضراء في Actions.**
- اقتراحات مهام وتوزيع ومسؤوليات ومواعيد وأولويات وساعات تقديرية في `docs/PHASE1_SCHEDULE.csv`.
- Issue templates وPR template، ودليل GitHub Desktop مصور بالكلام + سكريبت المناقشة.

## تشغيل المشروع على Windows

1. فك الضغط وافتح فولدر `Smart_Insurance_Phase1` في VS Code.
2. افتح Terminal → New Terminal في نفس الفولدر.
3. شغّل الأوامر التالية كل أمر لوحده:

```powershell
py -m pip install -r requirements-dev.txt
py -m pytest -q
py app.py
```

4. افتح الرابط المحلي الذي يظهر: عادة `http://127.0.0.1:7860`.
5. ابدأ Prediction واضغط Predict & save، ثم جرب History وCompare وDashboard.

**إن لم يعمل أمر `py`** جرّب `python` بدلًا منه. استخدم Python 3.11 إن أمكن. توقف الـ Gradio بـ `Ctrl+C`.

## مهم: Phase 1 بقى مطلوب فيه GitHub Actions

رسالة المعيدة الجديدة تطلب: Demo يعمل، GitHub Projects board مستخدم فعليًا، Issues + Priorities + Due Dates + Estimates + Milestones، أربعة أعضاء لهم مساهمات برمجية حقيقية، branches وcommits وPR review، وGitHub Actions لتشغيل اختبارات عند push/PR.

**النشر الدائم على الإنترنت ليس ضمن الشروط المذكورة لمرحلة Phase 1 في الرسالة الجديدة؛ لكنه كان مطلوبًا في Phase 2 في الرسالة السابقة.**

## تقرأ إيه بالترتيب؟

1. `docs/00_GITHUB_DESKTOP_STEP_BY_STEP_AR.md` — من أول إنشاء Repo وحتى المراجعة والـ Merge.
2. `docs/PHASE1_SCHEDULE.csv` — أسماء ومهام وأولويات وساعات ومواعيد مقترحة.
3. `docs/FOUR_STUDENT_CODING_GUIDE_AR.md` — تغييرات حقيقية مقترحة لكل واحد وأماكن الكود والاختبار.
4. `docs/ISSUE_CARDS_AR.md` — عناوين وDescriptions جاهزة للـ Issues.
5. `docs/PHASE1_SUBMISSION_CHECKLIST.md` — تأكدوا من إن المطلوب اتعمل فعلًا.
6. `docs/DEMO_SCRIPT_AR.md` — الكلام اللي تفهموه وتتدربوا عليه قبل المناقشة.

## تنبيه أكاديمي

الـ ZIP بداية برمجية جاهزة، **مش دليل على مشاركة كل عضو**. كل طالب لازم يبرمج تعديلًا فعليًا بنفسه، يختبره، ويعمل commit/PR بحسابه، ويشرح الكود في المناقشة. لا تفتعلوا سجل Git أو تنسبوا كود لحد تاني. واستأذنوا المعيدة إن إعادة استخدام الموديل من مادة Machine Learning مسموحة.
