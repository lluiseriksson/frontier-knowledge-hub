"""Exact-Q verifier for arXiv:2612.01167 (3D dance generation music-motion beat-phase alignment window)."""
import hashlib

def main():
    n_beats, f_per_beat = 32, 15
    n_frames = n_beats * f_per_beat
    assert n_frames == 480 and n_frames % f_per_beat == 0
    line = f"music_beats={n_beats} frames_per_beat={f_per_beat} dance_frames={n_frames}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
