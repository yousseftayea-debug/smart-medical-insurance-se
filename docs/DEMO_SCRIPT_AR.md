# سكريبت المناقشة — Phase 1 بعد الميدتيرم (28 نوفمبر–3 ديسمبر)

**الخطة: 7–10 دقائق لو الوقت يسمح. ما تحفظوش كلام عن features لم تنفذوها؛ كل واحد يشرح فعليًا اللي عمله.**

## يوسف طايع — 2 دقيقة

"مشروعنا Smart Medical Insurance Prediction System. بنستخدم موديل Polynomial Regression مدرّب من تكليف سابق ونبني حوله تطبيق Software Engineering جديد. أول جزء Prediction: بندخل age, sex, BMI, children, smoker, region. الكود بيتأكد من المدخلات وبعدين بيطلع تقدير للمصاريف السنوية. ده تقدير تعليمي مش سعر تأمين رسمي."

**اعرض:** Predict & Save → `predictor.py` → Issue وCommit وPR خاصين بيك. بعد كده افتح Actions ووضح إنه بيعمل `pip install -r requirements-dev.txt` ثم `python -m pytest -q` على Push/PR.

## شريف ياسر — 1–2 دقيقة

"بخزن نتيجة كل توقع في SQLite عشان تتعرض في History. فيه استعلامات parameterized لحماية مدخلات SQL. [لو طورت export] أضفت إمكانية تحميل البيانات التجريبية كـ CSV واختبرتها."

**اعرض:** History → ملفات `storage.py`، Test، Issue/PR/Review خاصين بيك.

## أحمد علي — 1–2 دقيقة

"المقارنة بتاخد Scenario A وScenario B، وتحسب الفرق B-A والنسبة مقارنة بالحالة A. [لو طورت changed fields] التطبيق بيوضح أي مدخلات اتغيرت. ده اختلاف Model predictions مش دليل سببي."

**اعرض:** Compare + الكود + test + Issue/PR/Review.

## محمود عاطف — 1–2 دقيقة

"الـ Dashboard بيقرأ التوقعات التجريبية من SQLite ويحسب count/average/min/max ومتوسطات حسب المنطقة. [لو طورت chart تاني] رسمت مقارنة بحسب حالة التدخين، مع التعامل مع الداتا الفاضية."

**اعرض:** Dashboard + code/tests + Issue/PR/Review.

## عرض GitHub Project Management — الجميع (2 دقيقة)

كل واحد يفتح الـ Issue بتاعته ويقول Priority + Due date + Estimated hours + Milestone + هل Todo/In Progress/Done. افتحوا Project Board وTable + Backlog + Issues بما فيها Bug/Problem حقيقي. اعرضوا 4 PRs عملها أصحابها وراجعها زملاؤهم، وواحد من Actions Runs أخضر. وضحوا إنكم بتستخدموا `main` للإصدار المستقر وbranches للتطوير.

## أسئلة ممكن تتسألوا

- **ليه Gradio؟** مناسب لـ Python ولمستوى الفريق وMVP سريع.
- **إيه دور GitHub Projects؟** توزيع العمل، تحديد الأولويات والمواعيد ومتابعة التقدم.
- **إيه الفرق بين Issue وPR؟** Issue = مهمة/مشكلة، PR = اقتراح تغيير في الكود يتم مراجعته قبل الدمج.
- **إيه GitHub Actions بتعمله؟** تشغل الاختبارات تلقائيًا بعد Push أو PR؛ ده CI مش Deploy.
- **هل كل الشغل كان من الفريق؟** Baseline اتجهّز قبل مرحلة التطوير؛ لازم توضحوا بصدق إيه اللي أضافه كل شخص في الـ PR الخاص به.
- **ليه مشروع ML قديم؟** بنستخدم موديل محفوظ كبداية وننفذ engineering features والتعاون الجماعي في SE (بعد أخذ موافقة المعيدة على إعادة الاستخدام).
