# Publishing Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes

**Krishiv Vaid** · University of Waterloo

Use a separate repository for this paper. Keep **Math Papers** as an index, with a short entry for each project. A separate repository lets this paper have its own verification workflow, issue tracker and releases. One combined repository is simpler for PDF-only papers that rarely change.

The ZIP contains a complete folder called `winkler-pairs`. Use this folder alone as the repository root. Keep this guide outside it. The commands below assume macOS or Linux and a new repository.

## 1. Review the draft

- The manuscript, PDF metadata, README and citation file identify Krishiv Vaid of the University of Waterloo. Review the byline and publication date before sharing.
- Keep the disclosure of AI assistance accurate. The work has computational checks and a written proof. Independent review of the normalization and lift would be especially valuable.
- Keep the claim precise. The result covers sizes 1 through 39 and the stated infinite families. Size 40 is the first outside the theorem. Avoid claims of a complete solution, a world record, or publication priority.
- No license has been chosen. Decide how you want to license the manuscript, code and data before inviting reuse. If using different licenses, state which paths each covers in the README.
- If you have changed the manuscript, rebuild and review the PDF before committing. With a standard TeX Live install, run `make paper` and inspect `main.pdf`. Copy the reviewed PDF to `winkler-pairs.pdf` to update the linked version. The included macOS build is described in the README.

## 2. Verify and inspect the file list

In Terminal, change into the extracted folder. One way on macOS is to type `cd `, drag the extracted folder into Terminal and press Return. Then run

```sh
python3 -O winkler_proof.py
python3 -O audit.py
```

Check for two disjoint sets of size 3,302, a 516,753-entry exclusion search, 19 verified printed words, 87 tested sizes, 879,034 replayed exchanges and 1,055 normalization tests. Re-extract a clean copy if files are missing.

The initial upload includes these 15 files.

| Files | Purpose |
| --- | --- |
| `README.md`, `main.tex`, `winkler-pairs.pdf`, `CITATION.cff` | Overview, editable paper, reader copy and citation metadata |
| `winkler_proof.py`, `audit.py` | Primary verifier and separate checks |
| `data/results.csv`, `data/verification.txt` | Reproducible values and expected output |
| `Makefile`, `.github/workflows/verify.yml` | Local commands and GitHub Actions |
| `.gitignore`, `.gitattributes` | Generated files to ignore and text settings |
| `offline/build.sh`, `offline/offline.tex`, `offline/tectonic-format-paper.tex` | Optional offline build for macOS |

Do not upload the surrounding workspace, temporary search files, chat transcripts, credentials, build logs or ZIP as a substitute for the extracted files.

## 3. Prepare the first commit

Use Git and the [GitHub CLI](https://cli.github.com/). Run `gh auth status` and use `gh auth login` if needed. Check that the selected GitHub account and Git commit name and email are the ones you intend to use.

```sh
git init -b main
git add README.md CITATION.cff main.tex winkler-pairs.pdf winkler_proof.py audit.py data Makefile .github .gitignore .gitattributes offline
git diff --cached --stat
git status --short
```

Review the staged names, add any approved license files separately, and commit.

```sh
git commit -m "Add sorting-pairs preprint and verifiable certificates through 39"
```

## 4. Create a private repository and push

The next command uploads the committed files to your GitHub account. Run it when you are ready to share them with GitHub. The default here is private so you can review the rendered files and build before publication.

```sh
gh repo create winkler-pairs --private --source=. --remote=origin --push --description "Exact values through 39 and an odd-size recurrence for Winkler's sorting pairs in bins (OEIS A013927)"
gh repo view --web
```

If you already created an empty repository on GitHub, skip the create command. Instead, set `git remote add origin https://github.com/YOUR-ACCOUNT/winkler-pairs.git` with the actual account name, then run `git push -u origin main`. If the repository already contains work, clone it first and copy in the reviewed files. Avoid force-pushing.

## 5. Review the repository

Check the README links, PDF, and the **Actions** tab. The two jobs verify the transcript and certificates, and compile the standard LaTeX source. Download the manuscript artifact and check its page breaks. The attached PDF uses an alternate TeX preamble and may paginate differently.

Suggested topics are `combinatorics`, `oeis`, `sorting`, `permutations`, `computer-assisted-proof` and `latex`. Invite a mathematical reviewer if desired. When ready for public access, review the entire commit history, then use **Settings → General → Danger Zone → Change repository visibility**. This is a separate decision from the initial push.

## 6. Add an entry to Math Papers

After making the paper public, add the following to the README of your existing Math Papers repository. Substitute the actual GitHub owner for YOUR-ACCOUNT. Use the direct PDF link for readers and the repository link for people checking the results. Keep private links out of a public index until the paper is public.

```markdown
### Sorting Pairs in Bins: Exact Values Through 39 and a Recurrence for Odd Sizes

Krishiv Vaid · University of Waterloo · December 2026

Exact minima through 39 bins and infinitely many larger sizes, with a proof and executable certificates.

[Paper](https://github.com/YOUR-ACCOUNT/winkler-pairs/blob/main/winkler-pairs.pdf) · [Code and data](https://github.com/YOUR-ACCOUNT/winkler-pairs)
```

## 7. Optional first release

Once the reviewed commit is on the main branch and the checks pass, create a tagged prerelease. The commands upload the paper and results, while GitHub also supplies archives of the tagged source.

```sh
git tag -a v0.1.0 -m "Initial research preprint"
git push origin v0.1.0
gh release create v0.1.0 winkler-pairs.pdf data/results.csv --verify-tag --prerelease --title "Sorting pairs in bins, preprint v0.1.0" --notes "Exact values through 39, an odd-size recurrence, and reproducible certificates. The general conjecture remains open."
```

Update the README with the stable release URL when available. For corrections, keep the original tag and publish a new version with a summary of changes.

## Official command references

[Create a repository](https://cli.github.com/manual/gh_repo_create) · [Change visibility](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/managing-repository-settings/setting-repository-visibility) · [Create a release](https://cli.github.com/manual/gh_release_create)
