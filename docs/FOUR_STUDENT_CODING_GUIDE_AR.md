# كل واحد من الأربعة يعمل إيه في الكود بنفسه؟

**ملفات المشروع الحالية فيها Baseline شغال. الأجزاء التالية تطويرات مقترحة لم تُنفذ مسبقًا، لكي تكون فيه مساهمة برمجية حقيقية لكل طالب.**

## 1) يوسف طايع — Prediction result details
- افتح `insurance_app/predictor.py`، وافهم `validate_customer()` و`predict()` وما تغيرش ترتيب Features.
- اكتب Function جديدة `format_customer_summary(customer)` ترجع نصًا مرتبًا فيه age, BMI, smoker, region، بعد validation.
- افتح `app.py`، عدّل `on_predict()` بحيث يظهر ملخص مدخلات العميل مع قيمة التوقع؛ احترم فكرة demo only.
- أضف `test_format_customer_summary` في `tests/test_predictor.py` لتتأكد إن النص فيه السن والـBMI والمنطقة. وجرب age=-1 لازم يعطي error.
- Commit: `feat(prediction): show validated profile summary`، وPR مرتبط بـ Issue P1-03.
- في المناقشة: اشرح إن validation بيحمي الموديل من القيم غير الصالحة، وإن الموديل محفوظ ولا يعاد تدريبه وقت الضغط.

## 2) شريف ياسر — Export history CSV
- افتح `insurance_app/storage.py` وافهم `save_prediction()` و`get_history()`.
- اكتب Function `export_history_csv(path=None)` تعتمد على `get_history()` وتخرج CSV داخل `data/exports/` أو Temporary folder (تأكد إن المسار متجاهَل في git).
- أضف زر تنزيل للـ CSV في Tab History داخل `app.py`، مع رسالة واضحة لو السجل فاضي.
- أضف اختبار في `tests/test_storage.py` يفحص وجود header وبيانات سجلين ويفحص الحالة الفارغة.
- Commit: `feat(history): export saved demo predictions to CSV`، وPR مرتبط بـ Issue P1-04.
- في المناقشة: اشرح SQLite والـ placeholders في SQL، وإزاي فايل `.db` المحلي مش بيتعمله commit.

## 3) أحمد علي — Show differences in scenario inputs
- افتح `insurance_app/comparison.py` وافهم `compare()` و`comparison_message()`.
- اكتب Function جديدة `changed_fields(first, second)` تعتمد على الـ validated scenarios وترجع أسماء المتغيرات اللي قيمتها اختلفت، مثل BMI أو smoker.
- عدّل `comparison_message` أو `on_compare` في `app.py` عشان يظهر أيضًا `Changed inputs: BMI, smoker` أو `No input differences`.
- أضف اختبار في `tests/test_comparison.py` للحالتين: بيانات متساوية وBMI مختلف.
- Commit: `feat(compare): explain changed input fields`، وPR مرتبط بـ Issue P1-06.
- في المناقشة: اشرح الفرق B-A والنسبة من A، وإن مقارنة التوقعات لا تثبت أسباب طبية.

## 4) محمود عاطف — Add second dashboard chart
- افتح `insurance_app/analytics.py` وافهم `get_summary()` و`make_region_chart()`.
- أضف mean predicted charges for smoker yes/no إلى `get_summary()` باستخدام `row['smoker']`.
- اكتب `make_smoker_chart(summary)` ترسم Bar chart باستخدام Matplotlib بنفس أسلوب `make_region_chart()`؛ لو مفيش بيانات ترجع None.
- في `app.py` أضف `gr.Plot` جديد وخلّي `dashboard_data()` ترجع 3 نتائج: metrics, region chart, smoker chart؛ حدّث outputs.
- أضف اختبار في `tests/test_analytics.py` يتأكد إن بيانات smoker summaries صح وإن الحالة الفارغة آمنة.
- Commit: `feat(dashboard): plot averages by smoker status`، وPR مرتبط بـ Issue P1-08.
- في المناقشة: اشرح المتوسطات والرسوم، وإنها مبنية على demo history مش إحصاءات حقيقية لشركة تأمين.

## خطوات مشتركة ضرورية

1. كل واحد يعمل الكود ويشغّل `py -m pytest -q`، وما يعملش Push لو فيه Tests فاشلة.
2. كل واحد يعمل Branch من main، Commit باسمه الحقيقي (الحساب الشخصي)، Push → Pull Request.
3. في الـ PR حط `Closes #N` برقم الـ Issue الحقيقي، واشرح إيه اللي اتغير وإزاي اختبرته.
4. زميل تاني يراجع، وأول ما Actions تبقى green يتم Merge.
5. قبل أي Feature جديدة اعملوا Pull لآخر main؛ لأن `app.py` ملف مشترك ويمكن يحصل Conflict.
6. لو تغييراتكم خلت حاجة تبوظ، سجّلوا Issue حقيقي بالمشكلة وخطوات ظهورها وصلحوها في branch `fix/...`.

**ما تستخدموش المسارات أو الـ functions المكتوبة فوق كدليل مساهمة حتى تنفذوها بنفسكم**. المكتوب هنا خطة تعلم وتنفيذ، مش تاريخ شغل تم بالفعل.
