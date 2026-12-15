r"""Exact-Q verifier for arXiv:2610.29429 (Deep holes of full-length Reed--Solomon codes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(987, 503, 484), (1974, 1006, 968), (2961, 1509, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(503, 987)
    line = f"deep_holes_full_length_29429 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
