from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import re
root=Path('../../winkler-pairs')
out=Path('../../outputs')
author=Path('author').read_text().strip()
given,family=author.rsplit(" ",1)
title="Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes"
readme=Path('baseREADME.md').read_text().replace('# Sorting pairs in bins',f'# {title}\n\n**{author}** · University of Waterloo · Preprint, 21 December 2026')
readme=readme.replace('Times New Roman, Helvetica Neue and Menlo','Times New Roman and Menlo')
readme=readme.split('Suggested citation for this draft')[0]+f'''[Citation metadata](CITATION.cff)

> {family}, {given}. *{title}*. Preprint, 21 December 2026.

Under the author's direction, OpenAI Codex conducted the searches, drafted the proofs and manuscript, and wrote the verification code. This preprint has not been independently peer reviewed. No claim of publication priority is made.
'''
(root/'README.md').write_text(readme)
(root/'CITATION.cff').write_text(f'''cff-version: 1.2.0
message: "Please cite the accompanying preprint when using these results."
title: "{title}"
type: software
authors:
  - family-names: "{family}"
    given-names: "{given}"
    affiliation: "University of Waterloo"
preferred-citation:
  type: unpublished
  title: "{title}"
  authors:
    - family-names: "{family}"
      given-names: "{given}"
      affiliation: "University of Waterloo"
  year: 2026
  month: 12
  notes: "Preprint, 21 December 2026. OEIS A013927."
''')
g=Path('guide.md').read_text()
g=g.replace('# Publishing the sorting-pairs paper',f'# Publishing {title}\n\n**{author}** · University of Waterloo\n\nUse a separate repository for this paper. Keep **Math Papers** as an index, with a short entry for each project. A separate repository lets this paper have its own verification workflow, issue tracker and releases. One combined repository is simpler for PDF-only papers that rarely change.')
g=g[:g.index('- The current draft')]+f'- The manuscript, PDF metadata, README and citation file identify {author} of the University of Waterloo. Review the byline and publication date before sharing.\n'+g[g.index('- Keep the disclosure'):]
g=g.replace('these 14 files','these 15 files').replace('| `README.md`, `main.tex`, `winkler-pairs.pdf` | Overview, editable paper and reader copy |','| `README.md`, `main.tex`, `winkler-pairs.pdf`, `CITATION.cff` | Overview, editable paper, reader copy and citation metadata |').replace('git add README.md main.tex','git add README.md CITATION.cff main.tex').replace('license or citation files', 'license files')
g=g.replace('## 6. Optional first release','''## 6. Add an entry to Math Papers

After making the paper public, add the following to the README of your existing Math Papers repository. Substitute the actual GitHub owner for YOUR-ACCOUNT. Use the direct PDF link for readers and the repository link for people checking the results. Keep private links out of a public index until the paper is public.

```markdown
### '''+title+'''

'''+author+''' · University of Waterloo · December 2026

Exact minima through 39 bins and infinitely many larger sizes, with a proof and executable certificates.

[Paper](https://github.com/YOUR-ACCOUNT/winkler-pairs/blob/main/winkler-pairs.pdf) · [Code and data](https://github.com/YOUR-ACCOUNT/winkler-pairs)
```

## 7. Optional first release''')
g=g.replace('with the stable release URL and author details when available','with the stable release URL when available')
(out/'GITHUB.md').write_text(g)
files=[p for p in sorted(root.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name!='.DS_Store']
print(len(files),[str(p.relative_to(root)) for p in files])
assert len(files)==15
with ZipFile(out/'winkler-pairs.zip','w',ZIP_DEFLATED) as z:
 for p in files:z.write(p,'winkler-pairs/'+p.relative_to(root).as_posix())
