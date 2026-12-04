import os
import sys
import glob
import shutil
import subprocess
import webbrowser

INSTANCE_ID = "544470591556318953869935339170919652692"
target_url = f"https://google-gruyere.appspot.com/{INSTANCE_ID}/"
reset_url  = f"https://google-gruyere.appspot.com/resetbutton/{INSTANCE_ID}"
out_name = "gruyere_wapiti_report.html"

wapiti_exe = shutil.which("wapiti") or os.path.join(os.path.dirname(sys.executable), "Scripts", "wapiti.exe")

print("Starting Wapiti scan... please wait.")
cmd = [
    wapiti_exe,
    "-u", target_url,
    "-x", reset_url,
    "-f", "html",
    "-o", out_name,
    "--max-scan-time", "60",
    "--max-attack-time", "30",
]

env = dict(os.environ, PYTHONUTF8="1")
subprocess.run(cmd, env=env)

def find_html_report(out):
    if os.path.isfile(out) and out.lower().endswith('.html'):
        return out
    if os.path.isdir(out):
        matches = glob.glob(os.path.join(out, "*.html"))
        if matches:
            matches.sort(key=os.path.getmtime, reverse=True)
            return matches[0]
    candidates = glob.glob(out + "*/*.html") + glob.glob(out + "*.html")
    if candidates:
        candidates.sort(key=os.path.getmtime, reverse=True)
        return candidates[0]
    return None

report_path = find_html_report(out_name)

if report_path:
    abs_path = os.path.abspath(report_path)
    print("Report file found:", abs_path)
    webbrowser.open('file://' + abs_path)
else:
    print("No HTML report found.")