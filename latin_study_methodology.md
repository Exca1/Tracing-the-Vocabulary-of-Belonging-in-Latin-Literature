# How the Latin word-study workbook was produced: code, procedure and technical details

Prepared 18 Dec 2026 from the working session itself; revised 25 Dec 2026 (Latin Library stage added, corpus figures and parser corrected, section 5 rewritten). Read sections 1 and 2 first: they say which code is verbatim, which had to be reconstructed, and that the study ran in two different stages.

## 1. Provenance of the code in this package (important for citing it)

The workspace that ran batches 1-16 was reset after batch 16, and the scripts it held were deleted. This package is therefore a mix:

| File | Status |
|---|---|
| `03_dump_contexts.py`, `04_row_helper.py`, `05_verify_quotes.py` | **Verbatim** copies of the batch-16 scripts as they were run (only data paths are placeholders). |
| `06_build_workbook.py` | **Near-verbatim**: batch-15 build script as printed in the session, plus the batch-16 edits. Not runnable as-is (two dependencies were lost: dicts `KEY`/`SEARCH` from an older script, and the final styling/saving block is abbreviated to a comment). |
| `01_parse_perseus.py`, `02_concordance.py` | **Reconstructions**, written on 18 Dec 2026 to do the same job. The original `parse15.py`, `hits15.py` and the per-term pattern file `P13.json` could not be recovered. |

Validation of the reconstruction against numbers recorded at the time of batch 16 (run on the 12 batch-16 files):

* **Parser: exact.** 1,859 units in total and the same unit count for each of the 12 works (Sidonius 32, Apologeticum 505, De Spectaculis 30, Helviam 121, Marciam 137, Polybium 98, Constantia 83, Ira 485, Otio 35, Providentia 68, Tranquillitate 139, Vita Beata 126).
* **Concordance: partial.** 31 of 51 terms give exactly the hit count recorded in batch 16; 20 differ (e.g. hostis 68 vs 61, princeps 42 vs 32, pius 43 vs 66, mollities 38 vs 17, erus 8 vs 0, fides 107 vs 96). The differences come from the exact regular expressions, which I wrote from memory of their intent. **Do not describe `02_concordance.py` as the code that produced the workbook.** If the paper needs the true patterns, they have to be re-derived from the workbook's "Coverage" and `Cov - ...` tabs, which record the pattern text per term, or the concordance should be rerun with the reconstructed file and the paper should say so.

## 2. The study ran in two stages (read this before the pipeline)

| | Stage 1: Latin Library (initial run) | Stage 2: Perseus TEI/EpiDoc XML (batches 1-16) |
|---|---|---|
| Source | thelatinlibrary.com pages and search snippets fetched during the conversation | XML files I uploaded |
| Retrieval | The model fetched pages and read what it retrieved. No script, no regex concordance, no full-text search of every work. | Parser plus one regex per term over every unit (sections 4.1-4.3) |
| Quotation checking | None by script. The workbook's own notes record which quotations were "fetched earlier in this conversation, not re-fetched" and one clause confirmed from a Wikipedia quotation of the same chapter, not from the Latin Library. | Every quotation and reference checked against the XML (section 4.5) |
| References | Where the page showed no chapter number the entry gives the book only or an approximate line ("ca."). | Generated from the XML division numbers |
| Completeness claim | None. It retrieved examples. | Frequency counts are exhaustive over the files supplied; sense judgements for frequent terms rest on a sample (section 4.3) |
| Record that survives | The first sheet's rows, the "Cov - Latin Library" tab (a Yes/blank table of which terms have a passage in which period) and the Latin Library notes in the "Notes & Verification" tab. 84 rows in the main sheet carry thelatinlibrary.com URLs. | Coverage tabs (about 15 "Cov - ..." tabs), scripts 03-05 verbatim, 01-02 reconstructed |

### 2.1 The Stage 1 prompt (as I gave it, verbatim)

> I want you to access the thelatinlibrary.com and review these authors along with all of their work listed.
> Start with these Plautus,Cato the Elder, Cicero.
> Once you finish reviewing this I want you to review the following words:
> hostis, peregrinus, barbarus, villa, casa, virtus, pietas, gratia, caritas, persona
> After reviewing this words I want you to provide the text example and explination as to why you think that is the meaning of the word based on the authors text. I also want you to include which author and which text was reviewed along with the location of it in the text

I then repeated the request with the next batch of words until all 50 had been done, and later asked for the period to be added ("include the period"), for further authors, and for each new batch to be added to the same file.

What my prompt did and did not supply:
* It supplied: the authors to start with, the words, and the output wanted (a text example, an explanation of the meaning, author, text and location).
* It did not supply: a sense inventory, baseline meanings, criteria for what counts as evidence, a hierarchy of evidence, a periodisation scheme, or rules for when to split a row. I asked for periods in a later message; the scheme and the author dates were applied by the model from its own knowledge.
* "Review ... all of their work listed" is the request. What the notes show was done is retrieval of pages and snippets, not a reading of every work.
* **Where the Base Line Meaning column came from is not established by this record.** The model's Latin Library notes address me as "you" and refer to "your row" (for example a De Officiis reference and an Ad Atticum entry "kept as you wrote it"), which implies a file with earlier rows existed in that conversation, but my prompt above contains no meanings. I still need to check the first messages of the original chat before the paper says how the baselines reached the model. The workbook's "Base Line Meaning" cells match the Core Gloss column of my lexicon file for 50 of 50 terms, but as far as I can tell the model was never shown that file.

### 2.2 The term list changed after the first prompt
The first prompt's ten words were hostis, peregrinus, barbarus, villa, casa, virtus, pietas, gratia, caritas, persona. The final workbook has 51 term groups (50 list terms plus the *erus / herus* comparison group). Of the first ten, four are in the workbook as their own groups (hostis, peregrinus, barbarus, virtus). *Pietas* appears only inside "impius / pius". *Villa*, *casa*, *gratia*, *caritas* and *persona* are not in the workbook. The record does not show when or why the list changed. The paper should state which list was used and say that the first-prompt words not in the final list were dropped (or, if they were studied separately, where that is recorded).

## 3. Pipeline in one picture (Stage 2, Perseus XML)

```
Perseus TEI XML files (uploaded by me)
   |  01_parse_perseus.py (deterministic)
   v
units.json : one record per verse line or prose section {work, author, ref, kind, text, norm}
   |  02_concordance.py (deterministic; one regex per term, run on the normalised text)
   v
hits.json : term -> list of unit indices      + hit table (term x work)
   |  03_dump_contexts.py (deterministic selection: all hits if <= 14, else ~16 evenly spaced across works)
   v
d1.txt d2.txt d3.txt : KWIC lines that the model reads            <-- model judgement starts here
   |  the model writes rowsQ1.py ... : add(term, baseline, output, reasoning)   (hand-authored text, one paragraph per row)
   v
05_verify_quotes.py (deterministic): every <<Latin quotation>> must occur in the XML text; every ref must exist
   |  06_build_workbook.py (deterministic): resolves refs, copies the passage text from the XML, inserts rows, updates Coverage, Notes
   v
latin_word_study_master.xlsx  --> LibreOffice headless recalculation --> checked for formula errors
```

## 4. Step-by-step technical description (Stage 2)

### 4.1 Parsing (`01_parse_perseus.py`)
* Library: Python 3 `xml.etree.ElementTree`. The files come in two encodings: modern EpiDoc (`<TEI>` in the TEI namespace, `<div type="textpart" n=...>`) and the older Perseus form (`<TEI.2>`, no namespace, `<div1>`, `<div2>`...). The parser strips namespaces and treats `div`, `div1`..`div5` alike.
* A **unit** is the lowest-level division that contains text (a prose section or a letter) or, in verse files, a single `<l>` line. Rule used: if a leaf division contains any `<p>`, the whole division is one prose unit (this keeps verse quotations embedded in Seneca's prose inside their section); if it has `<l>` but no `<p>`, each line is a unit.
* `<note>`, `<head>` and `<bibl>` are skipped; the header (`teiHeader`) is never read for text.
* Reference label = the `n` attributes of the enclosing divisions joined by dots (e.g. `12.7.2` Helviam, `9.XVI` Sidonius).
* Several Perseus files contain HTML named entities (`&lsquo;`, `&rsquo;`, `&mdash;` and others) that are undefined in XML and make the parser fail. The corrected `01_parse_perseus.py` replaces every named HTML entity (except `&amp; &lt; &gt; &quot; &apos;`) with its character before parsing. The earlier version of this package handled only `&lsquo;` and `&rsquo;`, which was enough for the batch-16 files but fails on the full upload set.
* `norm` = NFD, accents removed, lower case, j to i, v to u, `æ`/`œ` expanded, all non-letters removed (this also drops Greek). All searching uses `norm`; the display text keeps the original spelling.

### 4.2 Term search (`02_concordance.py`, reconstructed)
* One regular expression per term (51 term groups; 50 terms plus the erus comparison row). Patterns are written for `norm`, so they use `u` for `v` and `i` for `j`. They deliberately over-match (stems such as `\bsuperstit\w*`, `\bu[uo]lg\w*` for vulgus/volgus...) so that nothing is missed; lookalikes are then removed by reading.
* Unit of counting: a unit that matches counts once, however many times the word occurs in it. The "hits" in all tables are units (lines or sections), not tokens.
* Known pitfalls that the over-matching creates, and that the reading step has to catch: *superstes* for *superstitio*; *gallina*, *Gallio*, *Gallicanus* for *Gallus*; *germanus* "brother" for *Germanus*; *poena* for *Poenus*; *Christus* for *christianus*; *populus* "poplar"; *servare* and the name *Servius* for *servus*; *pietas* for *pius*; *ero* for *erus* (in the reconstruction).
* Pitfalls of under-matching (the reason a "not attested" claim is only as good as its pattern): word order for *novus homo* (the earlier batch missed five of six Cicero hits at first), spelling variants (*volgus*/*vulgus*, *haeresis*/*heresis*), and variant forms not in the pattern.

### 4.3 Selecting what the model reads (`03_dump_contexts.py`, verbatim)
For each term: if there are at most 14 matching units, all are printed; otherwise about 16 are printed, spaced evenly through each work's hit list and spread across works (`per = cap // number_of_works`). Each printed line is the unit reference plus about 90 characters before and 150 after the match (the whole unit if it is under 240 characters). **This is a sampling step, and the 14/16 rule is the batch-16 setting.** Earlier batches read larger samples where the sample size was recorded (12-62 per term; the 54 coverage records that give "N of M read" total 1,561 of 5,966 matches, about 26%), and 319 of the sampled records say only "evenly spaced sample" without a number. For high-frequency terms the model reads roughly 10-15% of the hits (batch 16: christianus 139 hits, 15 read; fides 96, 10 read; virtus 138, 11 read; alienus 104, 12 read; religio 51, 13 read), plus any additional lines it looked up by hand with ad hoc searches. Frequency counts are exhaustive; sense judgements for the big terms are not.

### 4.4 Writing the rows (model judgement)
* For each term the model wrote one or more rows by hand (one paragraph of reasoning per row), following my standing rules: one row per distinct sense or period change, otherwise examples in one row; honest statement of evidence quality; a "NOT ATTESTED" row (with the pattern searched) when nothing was found.
* Batch 16 produced 84 rows (1,664 rows in the master after it). The "Base Line Meaning" cell is not written by the model in later batches: the build script copies it from the term's first existing row. For how the first rows' baselines arrived, see section 2.1.
* Conventions: every Latin quotation in the reasoning is wrapped in `<<...>>`; translations and glosses are the model's own; any identification that is not stated in the Latin line (who a person is, what a king is called, what a poem refers to) is flagged "from my own knowledge"; author dates come from the model's memory and are labelled as such in the author column.

### 4.5 Verification (`05_verify_quotes.py`, then again inside `06_build_workbook.py`)
1. Every `(work, ref)` the row cites must exist among the parsed units.
2. Every `<<phrase>>` must appear, after normalisation (accents, case, u/v, i/j, punctuation), as a contiguous string in the text of the batch. Batch 16: 393 phrases, 0 not found, 0 unresolved references.
3. Warning check: each cited unit should contain at least one of the row's quotations.
4. The `add()` helper resolves a quotation to the *first* unit that contains it and appends ` [Work ref]`. If the same phrase occurs in several places, the label is the first one.
What this does **not** prove: that the translation is right, that the sense assigned is right, that the right occurrence is the one the sentence is about (first-match labelling), or that a term absent from the sample is absent from the sense inventory.

### 4.6 Building the workbook (`06_build_workbook.py`)
* openpyxl loads the master, assigns the author string and period label from the `AU` table (work to author/period; period labels are fixed strings such as "Silver Latin (early Empire), c. AD 17-130"), and for each row builds the "Passage Text" cell **mechanically from the XML text** (the sentence around the match; for verse the preceding line is added). The passage column therefore cannot contain a quotation the XML does not contain.
* New rows are inserted after the term's existing rows from earlier batches; a new column in the "Coverage" tab records how many rows each term got in the batch; a new "Cov - ..." tab records for every term how many units matched, how many were cited, how the matches were read ("all N matches read" or "evenly spaced sample") and the pattern used; the Notes tab gets a section with source, periods, method and caveats. An assertion stops the build if the set of terms differs from the master's 51.
* The file is then recalculated headless with LibreOffice (`soffice --headless --convert-to xlsx`) and scanned for any cell beginning with `#` (formula errors): none in batch 16.

### 4.7 Environment
Linux container in Anthropic's cloud, Python 3, `xml.etree.ElementTree`, `re`, `json`, `unicodedata`, openpyxl, LibreOffice. No machine-learning library, no embeddings, no fine-tuning: the only model component is the language model reading the printed concordance lines and writing text. Batch 16 ran in a session configured as `claude-sonnet-5-5`; the model and effort setting for earlier batches and for Stage 1 are not recorded in the workbook (the header cell says "Claud - Sonnet - Medium").

## 5. What was deterministic and what was model judgement

| Step | Who/what | Reproducible? |
|---|---|---|
| Parsing XML to units | script | yes (parser reconstructed and unit counts match exactly) |
| Finding candidate hits | script (regex) | yes if the patterns are fixed; the original patterns are not recoverable |
| Choosing which hits are read | script (even spacing) | yes |
| Deciding the sense, grouping into rows, writing reasoning | model | no: depends on the sample, the prompt and the model run |
| Choosing a baseline meaning | me / previous rows | copied by the script |
| Period labels | model's memory | no independent source |
| Exact quotations and passage text | script checks and copies from XML | yes |
| Translations, glosses, identifications | model | not machine-checked |

## 6. Points to check against this record
1. **Two stages.** Statements such as "searching was exhaustive" or "every quotation was verified against the source" describe Stage 2 (Perseus XML) only. Stage 1 (Latin Library) retrieved pages and snippets and was not script-verified (section 2).
2. **Inputs to the model.** My Stage 1 prompt gave the model the authors, the words and the output format; it gave no sense labels, no evidence criteria and no periodisation (section 2.1). How the baseline-meaning column reached the model is not established; I should not claim either that it was supplied or that it was not until I have checked the first messages of the original chat. Stage 2 batches also relied on the standing rules in my messages (same format, new row for a change of sense, text reference per period, update the same file).
3. **Term list.** The first prompt's ten words differ from the final list (section 2.2). My paper's "fifty terms" also needs the note that the workbook has 51 groups (the 51st, *erus / herus*, is a comparison group).
4. **Periods and dates.** Period labels and author dates are the model's own and come from its general knowledge, not from a reference work or the XML headers. 5,054 of 8,072 author lines (about 63%) carry an explicit "date from memory" note, in later batches; earlier batches have dates without the flag but produced the same way. The same period name carries different ranges in different rows, because the ranges are author dates, not period boundaries.
5. **Retrieval vs interpretation.** True of the Stage 2 pipeline, with one qualification: retrieval recall is set by regular expressions the model wrote, and a few were wrong at first (volgus, word order of novus homo). The reconstructed run shows how sensitive hit counts are to pattern choices (31/51 terms identical).
6. **Negative claims.** "NOT ATTESTED" rows (95 in the workbook) record a pattern search over every unit in Stage 2. Statements that a sense is absent in a frequent term rest on the lines read (section 4.3). In Stage 1 "not found" means not found in the pages retrieved.
7. **Quote checking.** "Every quotation appears verbatim" is true as a string test on the batch's text for Stage 2. It does not test which passage the label points to (first match), the translation or the sense.
8. **Corpus size (Perseus portion only).** Re-parsing all 319 uploaded XML files with the corrected parser gives 270 unique works (duplicate uploads of the same work counted once), 237,539 units and about 4.46 million words (257,263 units if all 319 files are counted with duplicates). Three of those 319 files are no longer in the uploads folder: re-running the corrected parser on the 316 XML files present on 25 Dec 2026 gives 257,078 units with no parse failures, so a re-run today will differ slightly from the figures above. Earlier figures in the session (261 works, 224,405 units, 4.43 million words) were too low because one file failed to parse. These figures exclude the Latin Library texts, which were not saved as files, and any works from earlier batches no longer in the uploads folder. No token count is available; my paper's "4.65 million tokens" is an estimate and should be labelled so.
9. **Row and passage counts.** The workbook has 1,664 data rows (1,569 sense rows, 95 "NOT ATTESTED" rows) in 51 term groups. A count of blank-line-separated passage entries in the Passage Text column gives 7,967, not 7,807; I need to reconcile this with my draft. The sum of matches in the coverage tabs (59,129) counts a unit twice if it matches two terms, and the Plautus and Latin Library tabs record no counts.
10. **Prior-work comparison and "38 senses".** Nothing in the workbook or the session record shows the classicist's 38 preselected senses or a Lewis & Short comparison; the paper must describe those from our own files.

## 7. Re-running
```
bash run_parse_batch16.sh            # edit the paths to your copies of the Perseus files
python3 -I 02_concordance.py units.json hits.json
python3 compare_to_recorded_counts.py   # shows which terms differ from the recorded batch-16 counts
```
