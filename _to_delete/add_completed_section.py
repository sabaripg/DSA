import re, sys

path = "Study_Roadmap.html"
content = open(path, encoding="utf-8").read()

# 1. Add CSS for the "done" badge, right after the hard badge rule
css_anchor = "  .badge.hard{background:rgba(198,40,40,.10); color:var(--hard); border:1px solid var(--hard);}\n"
if content.count(css_anchor) != 1:
    print("FAIL: css_anchor not found exactly once"); sys.exit(1)
css_addition = "  .badge.done{background:rgba(14,138,118,.10); color:var(--accent2); border:1px solid var(--accent2);}\n"
content = content.replace(css_anchor, css_anchor + css_addition, 1)

# 2. Insert the Completed section at the end of <main>, before </main>
main_close = "\n</main>"
if content.count(main_close) != 1:
    print("FAIL: </main> anchor not found exactly once"); sys.exit(1)

completed_section = '''
<h2 class="phase">&#9989; Completed <span class="phase-total" id="completed-total">0 files</span></h2>
<p class="phase-desc">Files you've finished studying, moved out of their phase once done — tell me a file is complete and I'll move its row here.</p>
<table class="plan" id="completed-table">
<tr><th>Day</th><th>File</th><th>Problems</th></tr>
<tr id="completed-empty-row"><td colspan="3" style="text-align:center; color:var(--muted); padding:16px;">No files marked complete yet.</td></tr>
</table>
'''

content = content.replace(main_close, completed_section + main_close, 1)

open(path, "w", encoding="utf-8").write(content)
print("SUCCESS")
