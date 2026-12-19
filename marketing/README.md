# Marketing videos

## 5-step-call-to-appointment.mp4 (2026-12-19)

39-second vertical video (1080×1920, H.264, silent) for Reels, TikTok,
Shorts and LinkedIn: "The 5-Step Call to Appointment Framework" for HVAC and
remodeling contractors (Answer, Understand, Capture, Schedule, Confirm),
ending with the question "Which step is the weakest in your call handling?".

Made for free with an HTML animation (`5-step-call-to-appointment.html`)
rendered frame by frame (`render.cjs`, Playwright) and encoded with ffmpeg:

    node render.cjs 5-step-call-to-appointment.html frames 30 39
    ffmpeg -framerate 30 -i frames/f_%05d.png -c:v libx264 -crf 20 -pix_fmt yuv420p out.mp4

To change the text, edit the HTML and render again.

### With music: 5-step-call-to-appointment-music.mp4

Same video with an **original background track** made by `make_music.py`
(numpy only, synthesized from scratch, so no copyright or licensing issues).
It's 100 BPM, C–G–Am–F, and follows the scenes: a soft pad intro, an impact
on the strike-through, bass from the title, beat and arpeggio from step 1, a
lift at the journey scene, drums out on the question, and a fade out. Mixed
to about -15 LUFS:

    python3 make_music.py music.wav 39
    ffmpeg -i 5-step-call-to-appointment.mp4 -i music.wav -map 0:v -map 1:a -c:v copy \
      -af "loudnorm=I=-16:TP=-1.5:LRA=11" -c:a aac -b:a 192k -shortest out.mp4
