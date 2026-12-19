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
