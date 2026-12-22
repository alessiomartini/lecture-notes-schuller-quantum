# Instructions for Claude: Schuller, Quantum Theory notes

@~/.claude/templates/lecture-notes/RULES.md
Setup copied from `../lecture-notes-schuller-geometric-anatomy` (which copies Brunton/Mehrling): same preamble
machinery, `build.py`. When in doubt, do as that repo does.
Layout (since 2026-12-22): A4, one column, everything in the text; `coursenote` and `history` become PDF comments (plain text in a popup: keep them short, no essential formulas).

## Sources and how to use them
- The repo is **public**. `materials/` (transcripts, audio, PDFs, notes by others) is gitignored: check
  `git status` before every commit.
- One chapter per lecture (`chapters/chNN-<slug>.tex`), sections in the order of the lecture.
- Main source = the lecture itself: `materials/transcripts/CXX-VYY.txt` (`[m:ss] text`, from YouTube
  captions or local whisper). Paraphrase in clean English, fix mis-hearings. Mis-hearings found so far: "Herglot's/Hergloff's" = Herglotz, "Stiltius" = Stieltjes, "while representation" = Weyl, "serious" = series, "Clip Gordon/Klebsch-Gordan" = Clebsch-Gordan (lecture 15), "Stone-Fernoyman" = Stone-von Neumann [?] (all lecture 11).
  **Never drop content**: every definition, theorem, proof, example, remark, digression and student question goes
  in (side remarks in `aside`/`coursenote`, skippable material in `secondary`).
- Formal style: Definition / Theorem / Proof as on the blackboard, proofs in full. Ambiguous blackboard notation:
  reconstruct from context and the backup notes, mark `[?]` if unsure. Lecture wins over notes; note relevant
  differences in `secondary`.
- `\ts{C}{V}{m:ss}` on every point (C = chapter number, V = video of the chapter, normally 1), `\seg{C}{1}{text}` in the Sources box.
- Backup notes (Rea & Dadhley for QT, `materials/backup/`; Potnis for TP-2 lecture 8) only to check symbols and statements, never copied (no licence).
- Each chapter starts with Sources + a `reading` box pointing to the matching chapters of the other Schuller sets
  (Geometric Anatomy, Gravity and Light, Mechanik) and to his papers where useful.
- Exercises: short in the text, long ones verbatim in `appendices/appA-exam.tex`; passages taken out of the text go
  to `\section*{Set aside}` at the chapter end. Chapter end: `keyconcepts` box.
- Two courses in one repo: ch01-ch20 = TP-2 (German), ch21-ch41 = Lectures on Quantum Theory (English; lecture n = chapter 20+n).
  `\ts{C}{1}{m:ss}` with C = chapter number. `materials/videos-C5.csv` and `videos-C2.csv` are the inventories; `videos.tex` is generated.
- **Language**: German lectures are written in English; the first occurrence of a term keeps the German in parentheses,
  e.g. "phase space (Phasenraum)".
- **TP-2 lectures 11-20 use the FAU.tv German subtitles** (`materials/transcripts/raw/NNN-fau.de.vtt`, preferred over YouTube
  captions by `tools/transcripts.py`). Lectures 12-20 have no YouTube id: `videos.tex` has `\tsvideourl{C@1}{FAU.tv clip URL}`
  and `\ts`/`\seg` link to the clip page **without a start time** (FAU.tv ignores `?t=` and `#t=`, checked); the time is in the tag
  text, and the FAU.tv page has a clickable transcript. Lecture 11: times of YouTube and FAU agree up to 1:24:30.
- **QT lectures 1-21 (chapters 21-41) use the FAU.tv English subtitles** (`materials/transcripts/raw/qtNNN-fau.vtt`, preferred over
  YouTube captions by `tools/transcripts.py`; the "This audio is presented by..." jingle lines are dropped; the FAU recordings start late, e.g. lecture 1 at 4:01, so the gap before the first FAU cue is filled from the YouTube captions). `\ts` links to YouTube.
  FAU time + `FAU_OFFSET[n]` (dict in `tools/transcripts.py`) = YouTube time. **Measured only for lecture 1: offset 0** (+-1 s: same sentence
  at FAU 4:12 / YouTube 4:11, and the final sentence at 2:09:18 in both). Lecture 2 also 0 (+-3 s, checked against the YouTube whisper transcript). Lecture 3: 0 (end only: vtt 1:48:29 vs video 1:48:28). Lecture 4: 0 (end only: vtt 1:44:00 vs csv 1:44:10). Lecture 5: 0 (end only: vtt 1:45:35 vs csv 1:45:50). Lecture 6: 0 (end only: vtt 1:53:39 vs csv 1:53:40). Lecture 7: 0 (end only: vtt 1:42:16 vs csv 1:42:29; the vtt starts mid-sentence at 0:00 and so does the YouTube whisper transcript, whose same first sentence is at 0:18: the opening of the lecture is missing from both). Lecture 8: 0 (end only: vtt ends 2:07:23 = csv; starts at the greeting). Lecture 9: 0 (end only: vtt ends 1:49:58 vs csv 1:50:15; starts at the greeting). Lecture 10: 0 (end only: vtt ends 1:54:17 vs csv 1:54:20; starts at the greeting; no cue between 1:15:21 and 1:16:19). Lecture 11: 0 (end only: vtt ends 1:59:30 vs csv 1:59:41; starts at the greeting; no gap). Lecture 12: 0 (end only: vtt last cue 1:51:54 vs csv 1:52:25; starts at the greeting). Lecture 13: 0 (end only: vtt last cue 2:03:50 vs csv 2:04:23; starts at the greeting; no gap, longest pause 62 s at 1:36:55). Lecture 14: 0 (end only: vtt last cue 1:43:54, closing words to 1:44:23, vs csv 1:44:36; starts at the greeting; no gap). Lecture 15: 0 (end only: vtt last cue 1:54:48 vs csv 1:55:14; starts at the greeting; one pause without cues 1:30:59-1:31:41, nothing audible missing). Lecture 16: 0 (end only: vtt last cue 1:49:48 vs csv 1:50:15; starts at the greeting; no gap, longest pause about 45 s). Lecture 17: 0 (end only: vtt last cue 1:53:19-1:53:37 vs csv 1:53:33; starts at the greeting; no gap; **the content is measurements (axioms 3 and 5), not the oscillator: the inventory title repeats lecture 16's**). Lecture 18: 0 (checked against the YouTube captions at the start, at 1:23, 1:27 and at the end, within one cue of 30 s; the lecture ends 1:38:24-1:38:38, and the vtt only has "Thank you" filler cues every 30 s from 1:38:54 to 1:55:24, hence its end 1:55:26; `\ts` stays on YouTube, no `\tsvideourl`). Lecture 19: 0 (checked against the YouTube whisper transcript `raw/C2/019-*.whisper.txt` at the greeting, at 1:06:48, 1:25:25, 1:42:51 and the last sentence 1:51:44, within one FAU cue; vtt last cue 1:51:52-1:52:03 vs csv 1:52:11; no filler; the only fragmentary stretch is 1:44-1:46:30, completed from whisper; the inventory title is generic, the lecture is the *free* Schrödinger operator; mis-hearing "H3" = H_free). Lecture 20: 0 (checked against the YouTube whisper transcript `raw/C2/020-*.whisper.txt` at the greeting, at Floquet's theorem 53:13/53:20, at the student question 1:37:54/1:37:55 and at the last words 1:42:39/1:42:43, within one FAU cue; vtt last cue 1:42:39-1:42:54 vs csv 1:42:54; starts at the greeting, no gap, no filler; the lecturer says "lecture 12" in the greeting, a slip; mis-hearings "Flocke" = Floquet, "LODE" = ODE). Lecture 21: 0 (checked against the YouTube captions `raw/C2/021-*.en-orig.json3` at the greeting 0:08, at "Dirac sea" 52:15/52:15, "Hawking radiation" 1:28:18/1:27:54-1:28:20 and the exam announcement 1:33:29/1:33:27, within one FAU cue; vtt last cue 1:33:27-1:33:32 vs csv 1:33:45; no gap, no filler; **the content is relativistic quantum theory (Klein-Gordon, Dirac, Fock space), not periodic potentials: the inventory title repeats lecture 20's**; mis-hearings "Fox space" = Fock, "Schoeninger" = Schrödinger, "Dallon-Berschen" = d'Alembertian, "Prokka" = Proca). All 21 QT lectures are measured, offset 0 everywhere.
- Shared topics (Hilbert spaces, spectral theorem, measurement axioms, angular momentum/spin, composite systems, periodic
  potentials) are cross-referenced between the two parts, not merged. Reading for the paper: arXiv:2504.05532.

## Build and check
`cd lecture-notes && python build.py all`, then grep `build/main.log` for `\.tex:[0-9]+:`, `undefined`, `Overfull`
and look at the rendered pages. When writing LaTeX through the shell backslashes get mangled: use Edit/Write.
