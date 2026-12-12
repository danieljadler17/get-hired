# Document format: resume and cover letter

How to build the Word (.docx) and PDF files from `jobs/<job_id>.resume.yaml` and `jobs/<job_id>.cover.yaml`. Use whatever document tools the environment offers (for example Claude's own Word and PDF abilities, or a Word library plus a PDF converter). Settings in `preferences.template.resume` and `preferences.template.cover` override the defaults below.

## Output

- Folder: `<data folder>/applications/<job_id>/` (create it if needed).
- File name: the yaml's `output_name`, with `.docx` and `.pdf`.
- Set the document's author to the user's name and its title to `output_name`.
- After saving, count the PDF's pages. Report the page count, and for the cover letter the body word count (paragraphs only).

## Resume (ATS-safe)

Defaults: Letter size; margins 0.6 in on all sides; font Calibri; body 10.5 pt; all text black.

Never use tables, text boxes, columns, headers or footers, images, icons or skill bars. One column only, so applicant tracking systems read it in order.

In order:
1. **Name:** centered, bold, 16 pt.
2. **Headline:** centered, 11 pt.
3. **Contact line:** centered, 9.5 pt, 2 pt space after.
4. **Summary** (only if `summary.include` is true and there is text): section heading, then one paragraph.
5. **Experience:** section heading, then for each role:
   - a line with the title in bold on the left and the dates in bold on a right-aligned tab stop at the right margin (8.5 in minus both margins);
   - the org line in italics;
   - each bullet as a real bulleted list item (a Word list, not a typed character), using the standard bullet character U+2022 in the body font, never a Symbol-font bullet; left indent 0.2 in, hanging indent 0.15 in; line spacing 1.15; 3 pt after;
   - 8 pt space before each role after the first.
6. **Education:** section heading, then each degree as a title-and-dates line like a role (3 pt before entries after the first), followed by its `detail` line if present.
7. **Skills:** section heading, then one line per entry: the label in bold followed by ": " and the text, 1 pt after.

Section headings: the heading text in capitals, bold, 11 pt, 8 pt before and 3 pt after, with a thin black bottom border under the paragraph (a paragraph border, not a drawn line).

Other paragraphs: single line spacing, no extra space unless stated. Collapse any repeated whitespace in yaml text to single spaces.

Must be exactly one page. If it runs to two, cut content per `rules/tailoring.yaml` step 10. Never shrink the font below 10 pt.

## Cover letter

Defaults: Letter size; margins 0.75 in; font Calibri; body 11 pt; line spacing 1.05; all text black.

In order:
1. Name: centered, bold, 16 pt.
2. Contact line: centered, 9.5 pt, 18 pt after.
3. Date, 10 pt after.
4. Recipient lines, one per line, 10 pt after the last.
5. Subject line in bold, 10 pt after.
6. Salutation, 8 pt after.
7. Each paragraph, 8 pt after.
8. Sign-off, 18 pt after, then the signature.

Must be exactly one page. If not, tighten the longest paragraph; never shrink the font.

## Check before reporting

- Extract the PDF's text and confirm the reading order is top to bottom and the bullets come out as a standard bullet character.
- Confirm one page each.
