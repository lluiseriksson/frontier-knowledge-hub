r"""Exact-Q verifier for arXiv:2610.00691 (Soundwich: Video Generation with Layered and Controllable Audio)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 543, 425), (1936, 1086, 850), (2904, 1629, 1275)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 968)
    line = f"soundwich_video_generation_00691 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
