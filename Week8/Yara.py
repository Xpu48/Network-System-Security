import yara
rule_source = """
rule ContainsHTTP {
    strings:
        $s = "http"
    condition:
        $s
}
"""

sample = r"C:\Users\xengl\Downloads\ProcessMonitor\Procmon.exe"
rules = yara.compile(source=rule_source)
matches = rules.match(sample)
print(matches)