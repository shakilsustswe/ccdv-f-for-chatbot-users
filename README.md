# CCDV-F study kit

English | [日本語](README.ja.md)

Original practice material for Claude Certified Developer – Foundations. Not real exam content.

## What is here

| Path | What it is |
|---|---|
| `CCDV-F_Hands-on_Trainer.html` | The trainer (built file - do not edit by hand) |
| `CCDV-F_One-Page_Checklist.html` | One-page checklist |
| `Module*_Exercise.md`, `Claude_Code_Level2_Exercise.md` | Module exercises |
| `mcp_lab/` | Small MCP server lab |
| `src/trainer_base.html` | English source of the trainer - edit this |
| `src/questions/*.py` | Level 6 (Details) and Level 7 (Architect) questions |
| `src/levels/*.json` | Output of the question scripts |
| `src/i18n/en_*.json`, `ja_*.json` | English strings and Japanese translations |
| `src/i18n_runtime.js` | Japanese toggle code |
| `src/build.py` | Builds the trainer |

## Change the trainer

```powershell
python src/questions/arch_q.py    # only if you changed questions (also writes src/i18n/en_arch.json)
python src/build.py               # writes CCDV-F_Hands-on_Trainer.html
git add -A
git commit -m "Describe the change"
```

`build.py` prints a warning if a new English string has no Japanese translation yet.
Add it to a `src/i18n/ja_*.json` file and build again.

## Kept out of git

See `.gitignore`: API keys and `.env` files, the Pearson VUE screenshot, and third-party study material.

## License

[CC BY 4.0](LICENSE) - you may share and adapt this material, including commercially, as long as you credit the author (shakilsustswe) and link to the license.
