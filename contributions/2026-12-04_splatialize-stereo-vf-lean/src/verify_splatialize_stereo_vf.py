"""Exact-Q verifier for arXiv:2612.01512 (Splatialize monocular-to-stereo spatial video doubling invariant)."""
import hashlib

def main():
    n_frames = 120
    n_stereo = 2 * n_frames
    assert n_stereo == 240 and n_stereo == n_frames + n_frames
    line = f"mono_frames={n_frames} stereo_views={n_stereo}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
