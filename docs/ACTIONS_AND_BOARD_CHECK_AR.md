# التأكد من GitHub Actions والـ Project Board عند المناقشة

## GitHub Actions (مطلوب Phase 1)

Workflow جاهز: `.github/workflows/python-tests.yml`.
- يشتغل عند Push لفرع main أو `feature/**` أو `fix/**`، وعند فتح PR إلى main، ويمكن تشغيله يدويًا.
- Ubuntu + Python 3.11؛ يثبّت `requirements-dev.txt`؛ يشغّل `python -m pytest -q`.
- لا يرفع التطبيق للإنترنت: ده Automated Testing (CI) فقط، وده المطلوب حاليًا.

للتأكد:
1. افتح GitHub Repository → **Actions**.
2. من القائمة اليسار اختار `Phase 1 - Python Tests`.
3. افتح آخر Run وشوف Steps. لازم كلها خضرا وTest step فيها عدد passed.
4. افتح PR من واحد من الفريق، تأكد فيه Checks على PR وتطلع success.
5. لو مكتوب Workflow disabled أو Actions restricted، راجع **Settings → Actions → General** والصلاحيات المناسبة للـ Repo، بدون تعطيل ضوابط المؤسسة.
6. لو فشل، افتح الـ Job، شوف آخر red step والـ Traceback، أصلح الكود في Branch واعمل Push جديد؛ ما تعملش Merge مع فشل الاختبارات.

## GitHub Projects

وجود CSV وحده مش كفاية! المطلوب Project حقيقي يظهر فيه:
- **Board** بثلاث حالات: Todo / In Progress / Done.
- **Backlog** (Table) لكل Issues.
- `Assignees`, `Priority`, `Estimate (hours)`, `Due date`, `Milestone`.
- مهام لكل الأربعة وروابطها للـ Pull Requests.
- Progress حقيقي: Issue بدأت Todo وبقت In Progress وقت التنفيذ وDone بعد Merge.
- ميعاد انتهاء كل milestone visible في Issues → Milestones.

## Screenshot evidence للعرض (اختياري، مش بديل عن صفحة GitHub الحية)

- Running Gradio four tabs.
- GitHub Projects Board and Table fields.
- Issues list with Assignees.
- 4 PRs merged and reviewed, each from owner account.
- Latest Actions run green.
- GitHub Commits network / History showing 4 contributors.
