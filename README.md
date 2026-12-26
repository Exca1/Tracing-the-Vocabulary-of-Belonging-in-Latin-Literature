Tracing the Vocabulary of Belonging in Latin Literature

Supporting material for the paper Tracing the Vocabulary of Belonging in Latin Literature: Large Language Models and the Diachronic Semantics of Latin Identity Terms.

The study asks how well a large language model (Claude Sonnet 5.5, medium setting) can carry out sense-by-sense analysis of Latin identity and belonging terms across periods. This repository holds the model's requests and responses, the code that supported the work, and the resulting dataset, so that readers can check how each result was produced.

What the study did

The work ran in two stages. The model's job in both was to find passages for each term, assign a sense, quote the Latin, and explain its reasoning.

	
Stage 1 ran the Source	Latin Library (thelatinlibrary.com), pages read during the chat	Perseus Digital Library TEI/EpiDoc XML files uploaded to the chat
Authors at first	Plautus, Cato the Elder, Cicero	Plautus in batch 1, then further authors up to batch 16
Search	No script. The model read pages and search snippets.	Parsed text and a regex search per term
Verification	No scripted check	Every quoted string and reference checked against the XML

Stage 2 ran in 16 batches. Batch 16 covered Sidonius, Tertullian and Seneca. All results were written into one workbook.

Repository contents
Data
File	Description
Claud - latin_word_study_master.xlsx	The master dataset. One row per term sense per batch of texts, with the columns Term, Base Line Meaning, Model Output, Model Reasoning, Author, Passage Text and Latin Period. It also has coverage tabs (Cov - …) and a Notes & Verification tab.

Latin_Sociopolitical_Lexicon.xlsx	The lexicon of terms with core glosses used in the project. See the note on baselines below.
reconstructed_hit_table_batch16.txt	Hit counts per term from re-running the reconstructed parser and search on the batch-16 files.

Prompts and logs

File or folder	Description

Claud Request and Response Code/	The model's recorded requests and responses, including the first-pass Plautus scripts as logged.

Latin_word_study_prompt_conversation_with_timestamps.docx	The prompts I gave over the course of the work, with dates I added for my own messages. The dates under the model's replies were removed because they were not recorded.

latin_study_methodology.md	The full technical write-up: what each stage did, which parts are deterministic and which are model judgement, and a list of points that need checking against the record. Read this before relying on any figure.

Code (Stage 2, batch 16 pipeline)
File	Role	Status
01_parse_perseus.py	Parses the XML into units (a verse line or prose section) with author, work, reference and normalised text	Reconstructed

02_concordance.py	Runs one regex per term over the normalised text and counts matching units	Reconstructed

03_dump_contexts.py	Selects the passages the model reads: all hits if there are 14 or fewer, otherwise about 16 evenly spaced across the works	Verbatim copy of what ran

04_row_helper.py	Helper the model used to write each result row	Verbatim copy of what ran

05_verify_quotes.py	Checks that every quoted Latin string and reference exists in the XML	Verbatim copy of what ran

06_build_workbook.py	Copies passage text from the XML into the workbook and updates the coverage tabs	Verbatim, but not runnable on its own

compare_to_recorded_counts.py	Compares the reconstructed counts with those recorded in the batch-16 run	Helper written afterwards

run_parse_batch16.sh	Runs the parse step on the batch-16 files	Helper written afterwards

"Reconstructed" means the original script was not saved, so I rebuilt it from the logged behaviour. The reconstructed parser reproduces batch 16's unit counts exactly (1,859 units). The reconstructed concordance matches 31 of 51 recorded term counts, so its patterns differ from the originals for the other 20. The first-pass Plautus scripts (parse.py, conc.py, show.py) are copies of the code in the recorded log, and conc.py reproduces all 51 logged hit counts.

How the pipeline works
Parse. The XML is split into citable units with work, author and reference.
Normalise. Text is reduced to NFD, accents stripped, lower case, j→i, v→u, ligatures expanded, non-letters removed.
Search. One regex per term runs over each unit. Counts are units, not tokens.
Sample. The model reads every hit for rare terms and about 16 evenly spaced hits for common ones.
Judge. The model assigns senses, groups rows, writes the translation and reasoning, and labels the period.
Verify. A script confirms every quote and reference exists in the XML.
Build. A script copies the passage text from the XML into the workbook.

The deterministic steps are parsing, searching, sampling and checking. Sense assignment, translations, glosses and period labels are the model's judgement, and period dates were given from the model's memory.

Limitations
Sampled, not exhaustive. For common terms the model read a sample, not every match. The dataset gives examples of attested senses, not frequencies.
The quote check is narrow. It proves that a Latin string and its reference exist. It does not check that the sense is right.
Search patterns were written by the model. Raw counts include look-alike forms, for example hospes also matches hospitium.
Stage 1 has no script. Its results rest on pages the model read during the chat, and some references are approximate.
Corpus. The Perseus files parsed to about 270 unique works, about 237,000 units and about 4.46 million words. These figures exclude the Latin Library texts. The exact numbers depend on the files present when the parser is run.
Descriptions are in English. Senses are described in English, which shapes how they are grouped.
Baseline meanings. The workbook's Base Line Meaning column matches the Core Gloss column of Latin_Sociopolitical_Lexicon.xlsx for all 50 terms. How those baselines reached the model is discussed in latin_study_methodology.md.
Term list. The first Stage 1 prompt named ten words. The final workbook covers 50 terms plus an erus / herus comparison group. The methodology file lists the differences.
Re-running

The scripts need Python 3. Download the Perseus files from the Perseus Digital Library, point 01_parse_perseus.py at the folder, then run 02_concordance.py. Use compare_to_recorded_counts.py to see how far your counts differ from the recorded ones. Expect small differences from the recorded run, for the reasons given above.

Citation

If you use this material, please cite the paper. Add the full reference here once it is published.

License

See LICENSE.
