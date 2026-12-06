# Tier B: YouTube, last six months, ranked by view count

Four queries, run 14 September 2026: "filmmaking cinematography lesson", "directing
masterclass", "film editing rhythm", "short film craft".

## How this list was built, including what was excluded and why

1. Plain `ytsearch` ranks by all-time relevance, not recency, and `ytsearchdate` is not
   supported by the installed yt-dlp. The date-filtered search URL was used instead
   (`?search_query=<q>&sp=EgQIBBAB`, which is "this year" plus video type), 120 results per
   query.
2. Merged and de-duplicated by video id, then filtered to duration over 480 seconds, which
   left 236 candidates.
3. Upload date was probed per candidate, because flat search output reports `upload_date` as
   NA. 203 candidates fell inside the six-month window (on or after 2026-03-14).
4. **Relevance gate, applied deliberately.** Raw view rank over those 203 is dominated by
   videos that match the query string and not the subject: "Life of a DIAMOND in Minecraft"
   (1.67M views, matched "craft"), several 5-Minute Crafts compilations, Tamil and Telugu film
   review channels, and a large volume of Seedance and Higgsfield tool tutorials. A video was
   kept only if it is actually about cinematography, directing, editing or sound craft. The
   AI-tool tutorials were excluded for a second reason: that ground is covered by the
   `ai-video-generation` skill, and duplicating it here would double-count the weakest tier.
5. **Per-channel cap of three**, because one video-essay channel would otherwise have taken
   five of the twenty slots and the tier would stop being a survey.
6. The top of the surviving list was then taken in view order.

This is a documented departure from strict view-count ranking. It is recorded here rather
than hidden, because the overall standard for this skill is authority over popularity, and a
tier that led with Minecraft would fail that standard while technically satisfying the method.

## Transcripts obtained

24 transcripts, all over 8 minutes, all inside the six-month window, all with English
subtitles. Sorted by view count.

| id | title | channel | uploaded | duration | views | URL | found by |
|---|---|---|---|---|---|---|---|
| wyQ68WP4XJc | How Rajamouli Creates Magic / The Secret Behind His VFX | Fusion Flix | 2026-08-30 | 8m | 116382 | https://www.youtube.com/watch?v=wyQ68WP4XJc | film editing rhythm |
| JQKFbTXpM78 | Behind the Scenes of BETWEEN THE LINES | JAMESDRAKE TV | 2026-08-29 | 10m | 104749 | https://www.youtube.com/watch?v=JQKFbTXpM78 | short film craft |
| m4IihFP8tNM | The Uncomfortable Truth About Cinema ft. Pranay Reddy Vanga / Masters in Class  by st. | Student Tribe | 2026-08-30 | 54m | 82452 | https://www.youtube.com/watch?v=m4IihFP8tNM | directing masterclass |
| 0PLY8dMYl7s | The Secret to Great Action: Why Total Recall is a Directing Masterclass | Rowan J Coleman | 2026-08-23 | 10m | 82224 | https://www.youtube.com/watch?v=0PLY8dMYl7s | directing masterclass |
| xIziGrbSTF0 | How Christopher Nolan Killed the Cinematic Look | tographer | 2026-08-28 | 13m | 76072 | https://www.youtube.com/watch?v=xIziGrbSTF0 | filmmaking cinematography lesson |
| Ca4Sib5vai8 | Direction Masterclass  2026  ft. Hemanth M Rao / Masters in Class by st. | Student Tribe | 2026-08-21 | 81m | 62049 | https://www.youtube.com/watch?v=Ca4Sib5vai8 | directing masterclass |
| yWpak2tO4Os | David Fincher’s Directing Masterclass: The Psychology of the Frame | Rory Anderson | 2026-09-01 | 22m | 50370 | https://www.youtube.com/watch?v=yWpak2tO4Os | directing masterclass |
| bXRvwkFhqRM | How David Fincher Actually Directs a Movie | Rory Anderson | 2026-08-25 | 21m | 41684 | https://www.youtube.com/watch?v=bXRvwkFhqRM | directing masterclass |
| 7kS1T0EVyVE | How to Film Yourself and Look Cinematic | Giulia Gartner | 2026-09-03 | 10m | 36424 | https://www.youtube.com/watch?v=7kS1T0EVyVE | filmmaking cinematography lesson |
| EdtL7njAUwM | How Directors Film a Scene: From Shot Coverage to Editing 🎬 | Cam On Sam 2.O | 2026-09-03 | 9m | 31895 | https://www.youtube.com/watch?v=EdtL7njAUwM | filmmaking cinematography lesson |
| 65vDqKTkUPk | The Filmmaking Rule You Never Notice | StudioBinder Academy | 2026-08-20 | 9m | 20285 | https://www.youtube.com/watch?v=65vDqKTkUPk | filmmaking cinematography lesson |
| uagjXRAVF9A | When the director makes you do 50 takes | Rory Anderson | 2026-09-09 | 21m | 11322 | https://www.youtube.com/watch?v=uagjXRAVF9A | directing masterclass |
| Y9V7_0_d7YE | How Nolan made The Dark Knight | Rory Anderson | 2026-09-03 | 24m | 7847 | https://www.youtube.com/watch?v=Y9V7_0_d7YE | directing masterclass |
| zaEae9usE1U | Variety x Cartier Masterclass / Luca Guadagnino | Variety Events | 2026-09-10 | 42m | 6852 | https://www.youtube.com/watch?v=zaEae9usE1U | directing masterclass |
| urCAMKTsc6o | How Pro Editors Fix Messy Interview Dialogue | Inside The Edit | 2026-09-11 | 22m | 5591 | https://www.youtube.com/watch?v=urCAMKTsc6o | film editing rhythm |
| Ow120jo5rRE | 10 FILMING TIPS to Make Your Shots FEEL CINEMATIC | lacapturevisuals | 2026-08-13 | 9m | 5359 | https://www.youtube.com/watch?v=Ow120jo5rRE | filmmaking cinematography lesson |
| gOK-NHkH-oo | Editing Daredevil: Born Again, Lucky & Tuner / Behind Cutting the Perfect Crime | Manhattan Edit Workshop | 2026-09-05 | 79m | 1411 | https://www.youtube.com/watch?v=gOK-NHkH-oo | film editing rhythm |
| GFrW-ylN67c | 6 RULES of Cinematography That Have NOTHING to Do With Your CAMERA | The Indie Auteur | 2026-09-05 | 14m | 1120 | https://www.youtube.com/watch?v=GFrW-ylN67c | filmmaking cinematography lesson; directing masterclass |
| xWIhHYZiXtE | The Editing of BEEF Season 2 / Editor Lauren Connelly, ACE | Filmmaker U | 2026-08-21 | 56m | 160 | https://www.youtube.com/watch?v=xWIhHYZiXtE | film editing rhythm |
| 2DxqlQ9QP18 | Why You Can’t Look Away: Resident Evil 4 Remake’s Cinematography Explained | JC Virtual Cinematography | 2026-09-06 | 8m | 39 | https://www.youtube.com/watch?v=2DxqlQ9QP18 | directing masterclass |
| r0XIBsyc3fM | Breaking Down the Cut: Editors Panel | Impact24 PR | 2026-08-17 | 71m | 33 | https://www.youtube.com/watch?v=r0XIBsyc3fM | film editing rhythm |
| g9nnypymG9Y | Film Editor: John Axelrad | ROLL THE CREDITS | 2026-09-04 | 79m | 26 | https://www.youtube.com/watch?v=g9nnypymG9Y | film editing rhythm |
| ZdiKqdVDQNI | Master Class with Editor Sreekar Prasad / Exclusive Discussion on Film Editing & its Techniques 😍🔥🎞️ | Touring Cinemas | 2026-09-13 | 9m | 16 | https://www.youtube.com/watch?v=ZdiKqdVDQNI | film editing rhythm |
| 9wSEUyZF-YE | Film Editing & Sound Masterclass / The Magic of Post-Production / Film Culture & Society Ep. 29 | Learn With Jamal | 2026-08-26 | 17m | 3 | https://www.youtube.com/watch?v=9wSEUyZF-YE | film editing rhythm |

All obtained with `yt-dlp --write-auto-sub --write-sub --sub-lang en --skip-download
--sub-format vtt`, most of them auto-generated captions. See `method.md` for the
rate-limit and TLS workarounds that were needed partway through.

## What this tier contributed

Most of it is conventional wisdom already stated better by Tier A, and it is not repeated in
the skill. Seven claims survived as genuinely specific, testable and absent from the masters;
they are the `One voice` section of SKILL.md. The strongest of them, in order of how much they
change what we do:

1. **Cut the film before you generate it.** Rajamouli's unit has "80% of the scene cut ready
   before the actor comes on the set". [wyQ68WP4XJc]
2. **The modern cinematic look is a historical accident.** Dim, murky, desaturated, shallow,
   teal and grey traces to soft Kino Flo sources meeting very sensitive sensors around 2011.
   The named cheapest correction is a strong edge light. This matters to us because that murk
   is exactly the generated default, and it is what our own night shots look like.
   [xIziGrbSTF0]
3. **Deep focus, not shallow, makes a space legible**, against "the tiresome shallow focus
   blurry backgrounds we see in so many movies today". [0PLY8dMYl7s]
4. **Consistent screen direction is the only continuity independently generated shots have.**
   [0PLY8dMYl7s]
5. **Directing is making fast moments slow and slow moments fast.** Fincher. [uagjXRAVF9A]
6. **Silhouette, then backlight, then the face**, centre framed, crowd looking up. A copyable
   character-introduction recipe. [wyQ68WP4XJc]
7. **Fix the voice track's performance before cutting picture to it**, removing false starts,
   filler and uneven pauses, and only then "paint B-roll around this". [urCAMKTsc6o]

Per-video notes for the full set are in the scratch directory rather than here, because the
points that did not reach the skill are by definition the ones that did not earn shelf space.
