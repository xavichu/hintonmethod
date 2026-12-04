import sys, puzzles, video_audio
for s in (sys.argv[1:] or puzzles.PUZZLES):
    video_audio.build(s)
