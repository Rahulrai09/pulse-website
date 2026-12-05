# Pulse SEO build tools

Not deployed (`_src` is in .vercelignore). Scripts expect:
- the repo cloned at `/home/claude/site`
- a work folder at `/home/claude/work` (copy this folder there: `mkdir -p /home/claude/work/bn /home/claude/work/alt && cp -r _src/seo-tools/* /home/claude/work/ && cp _src/seo-tools/zt_clean.png /home/claude/work/bn/ && cp _src/seo-tools/altmap.py _src/seo-tools/rewrite.py /home/claude/work/alt/`)

## New guide workflow
1. Research and open every source. Write `content_X.py` (copy `examples/content_d9.py`): one dict per guide with date_iso/date_txt, file, banner, title (≤60), desc (≤155), h1 (≤70), snippet, body (use `table()`, `A()`, `<!--MID-->`), 5 facts, 8 FAQs, ~6 linked sources, related via `rel(file, banner_name, title)` (banner must exist as `image/Blogs Banners/<name> banner.webp`). End with `GUIDES += [...]`.
2. `touch /home/claude/site/<new files>`
3. Banners: copy `examples/mkbn_d9.py`, replace the `J=[...]` line, run it.
4. `python3 build6.py content_X.py` — must show words ≥1000, Flesch ≥60, 8 FAQs. Build refuses links to frozen pages.
5. Wiring: copy `examples/wire_d9.py`, edit `G`, `REL`, the hub list and the llms anchor line, run it (blogs list by date, hubs, product guide cards, related reading, sitemap, llms.txt).
6. Old pages: `upgrade_lib.upgrade(path, new_html, before_h2_id, toc, [(q, plain, html)], date_iso, date_txt)` for blog sections/FAQs; `acc_faq.add_acc_faqs(path, [(q, html)])` for product/category accordions.
7. FAQs: append to `js/faq-data.js` (`{"q","a","u"}`, file ends `];`) and insert into Supabase `faqs` (project vyknmwrcvfnpbcrjugik) with the next display_order, using a `with ins as (insert … returning 1) select count(*) from ins;` statement.
8. Frozen check, commit, push, IndexNow (OpenSEO project 257d31d4-e09a-4ea9-b64a-529d7c7e25ee), update `claude/pulse-master-log.md` in the project.

`fl.py content_X.py` scores readability per section. `altmap.py`/`rewrite.py` = site-wide image alt text rules.
