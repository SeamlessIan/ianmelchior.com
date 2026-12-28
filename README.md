# ianmelchior.com
My website


## Moonshot 1000 operating manual

Page: https://ianmelchior.com/projects/moonshot-1000/

`projects/moonshot-1000/index.html` is the source of truth. The PDF is built from it. To revise the manual:

1. Edit `projects/moonshot-1000/index.html`. Each `<section class="pg">` is one 8.5 x 11 inch page, and text that does not fit is cut off.
2. Run `python _tools/build_moonshot_pdf.py`. It needs Chrome or Edge.
3. Look at the PDF. Make sure that no page is cut off.
4. Commit the HTML and the PDF together, then push to `main`. The URLs do not change.

Style: aviation maintenance manual voice, ASD-STE100 Simplified Technical English, no em dashes, no emojis, acronyms defined on first use.

The page is listed in `projects/index.html`. If the test status changes, update the note there and the status note at the top of the manual page.
