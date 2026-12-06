# Reflection

*Written with Claude Code at my request; our teacher allowed an AI-written reflection. The
facts come from the AI log, the defect log and the test results.*

**From the first prompt to launch.** My first implementation prompt (6 December, 19:09) was
a list of facts: my school, my stack, my football history and my projects. Before it, the AI
had written the requirements, user stories, backlog and design, so the first version already
had the structure I wanted: a small pixel-art game with a title screen, levels, inventory,
achievements, a quest log, a save point and a GAME OVER page in Kazakh, Russian and English.
Most later changes came from looking at the running site. My photo as a 48-pixel portrait was
hard to recognise, so it became the real photo in a pixel frame. The bug-hunt easter egg was
replaced by a timeline of my path. I added a light theme, the KBTU logo and faint icons of my
real tech stack; the AI advised against big-tech logos because they would suggest a
sponsorship that does not exist, and I agreed. Later the pixel icons and square stars were
too harsh for the eyes, so the sprites were smoothed, the icons became vectors, and the
sections, languages and theme moved into a menu drawer. I also decided to remove the pause
button for the moving background; this is a known accessibility limitation (WCAG 2.2.2), and
only the system "reduce motion" setting stops the motion.

**What was verified.** The site is checked by an automated Playwright suite on the local
build and on the live site, by axe accessibility checks in both themes, html-validate, an
i18n completeness check and a privacy scan. An independent AI reviewer produced twenty
findings; each was checked and recorded as accepted, corrected or rejected with a reason.
The defect log shows why testing mattered: the first mobile layout pushed the Kazakh intro
below the first screen, and after the first upload the live site showed new HTML with old
cached CSS (DEF-08), which no local test could see. It was reproduced with a simulation and
fixed with versioned asset links and a new test. The checks also caught the AI's own
mistakes: project statuses I had never confirmed, a "no cookies" claim that was not true on
this host, and times in the AI log that were up to an hour off.

**Limitations.** The free InfinityFree plan adds a JavaScript bot check, so on this host the
site needs JavaScript on the first visit, and Lighthouse Performance is 76 instead of the
target 90 (DEF-11), although LCP is 2.2 s and the page weighs 291 KiB. The contact form only
opens the visitor's email app. Automated tests cannot show whether a real visitor understands
the game metaphor; that needs testing with people. The Kazakh and Russian texts were written
with AI help and still need careful proofreading.

**Next improvement.** I would fix DEF-11 first: absolute hreflang links, fewer moving icons
on phones and minified CSS. Then I would add screenshots and links for each project and a
downloadable resume, because they make the portfolio more convincing than any visual effect.
