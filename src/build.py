"""Build CCDV-F_Hands-on_Trainer.html from the sources in src/.

    python src/build.py

1. Reads src/trainer_base.html (English-only source of the trainer).
2. Replaces each Level found in src/levels/*.json (matched by its "t" title),
   so editing src/questions/*.py and re-running them updates the page.
3. Merges src/i18n/ja_*.json into the JA dictionary and injects it with
   src/i18n_runtime.js (the Japanese toggle).
4. Writes CCDV-F_Hands-on_Trainer.html in the project root.
"""
import glob, json, os, re

SRC = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(SRC)
OUT = os.path.join(ROOT, "CCDV-F_Hands-on_Trainer.html")


def obj_end(s, i):
    """Index of the bracket that closes the JSON object starting at s[i]."""
    depth, j = 0, i
    while True:
        c = s[j]
        if c == '"':
            j += 1
            while s[j] != '"':
                if s[j] == "\\":
                    j += 1
                j += 1
        elif c in "{[":
            depth += 1
        elif c in "}]":
            depth -= 1
            if depth == 0:
                return j
        j += 1


s = open(os.path.join(SRC, "trainer_base.html"), encoding="utf-8").read()

# --- levels ---------------------------------------------------------------
for f in sorted(glob.glob(os.path.join(SRC, "levels", "*.json"))):
    lv = open(f, encoding="utf-8").read().strip()
    title = json.loads(lv)["t"]
    key = '{"t": ' + json.dumps(title, ensure_ascii=False)
    assert s.count(key) == 1, f"{title}: found {s.count(key)} times in trainer_base.html"
    i = s.index(key)
    s = s[:i] + lv + s[obj_end(s, i) + 1:]

# --- Japanese -------------------------------------------------------------
JA = {}
for f in sorted(glob.glob(os.path.join(SRC, "i18n", "ja_*.json"))):
    JA.update(json.load(open(f, encoding="utf-8")))
rt = open(os.path.join(SRC, "i18n_runtime.js"), encoding="utf-8").read()


def rep(o, n):
    global s
    assert s.count(o) == 1, (o[:70], s.count(o))
    s = s.replace(o, n)


jsjson = json.dumps(JA, ensure_ascii=False).replace("</", "<\\/")
rep("/* ---------- views ---------- */", "const JA=" + jsjson + ";\n" + rt + "\n/* ---------- views ---------- */")
rep('el("p",{},"Original practice material. Not real exam content."));',
    'el("p",{},"Original practice material. Not real exam content."),el("div",{style:"display:flex;gap:6px;margin:4px 0 10px"},el("button",{class:""+(LANG==="en"?" on":""),style:"width:auto;flex:1;justify-content:center;border:1px solid var(--bd)",onclick:()=>setLang("en")},"EN"),el("button",{class:""+(LANG==="ja"?" on":""),style:"width:auto;flex:1;justify-content:center;border:1px solid var(--bd)",onclick:()=>setLang("ja")},"日本語")));')
rep("li.innerHTML=t;return li;", "li.innerHTML=L(t);return li;")
rep('if(tab==="try")[].concat(mod.widget)', 'if(tab==="try"&&LANG==="ja")box.append(el("p",{class:"mut"},"※ Try it の一部の演習は英語のままです。"));if(tab==="try")[].concat(mod.widget)')
rep('el("div",{class:"mut"},it.sc.t+" - "+DOM[q.d][0]+(MX.flag[i]?" - flagged":""))',
    'el("div",{class:"mut"},L(it.sc.t)+" - "+L(DOM[q.d][0])+(MX.flag[i]?" - "+L("flagged"):""))')
rep('"ABCD"[j]+". "+t+(j===q.a?"  [correct]":"")+(j===MX.ans[i]&&j!==q.a?"  [your answer]":"")+" - "+q.why[j]',
    '"ABCD"[j]+". "+L(t)+(j===q.a?"  ["+L("correct")+"]":"")+(j===MX.ans[i]&&j!==q.a?"  ["+L("your answer")+"]":"")+" - "+L(q.why[j])')
rep('name:md.title.replace(/\\s*\\(.*\\)$/,"")', 'name:L(md.title).replace(/\\s*[（(][^（()）]*[)）]\\s*$/,"")')

# --- check: every English string of the levels has a translation -------------
missing = []
for f in glob.glob(os.path.join(SRC, "i18n", "en_*.json")):
    missing += [x for x in json.load(open(f, encoding="utf-8")) if x not in JA]
if missing:
    print(f"WARNING: {len(missing)} English strings have no Japanese yet, e.g. {missing[0][:60]!r}")

open(OUT, "w", encoding="utf-8", newline="").write(s)
print("Built", os.path.relpath(OUT, ROOT), "- JA entries:", len(JA))
