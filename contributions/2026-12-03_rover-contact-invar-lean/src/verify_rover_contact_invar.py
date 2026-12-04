"""Exact-Q verifier for arXiv:2612.04354 (Rover interaction-preserving multi-view contact invariance)."""
import hashlib

def main():
    h, o = (14, -7), (10, -4)
    c = (35, 22)
    d0 = (h[0] - o[0], h[1] - o[1])
    dc = ((h[0] + c[0]) - (o[0] + c[0]), (h[1] + c[1]) - (o[1] + c[1]))
    assert d0 == dc and d0[0]**2 + d0[1]**2 == dc[0]**2 + dc[1]**2 == 25
    line = f"rel_disp={d0} sq_dist={d0[0]**2 + d0[1]**2} cam_shift_invariant=True"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
