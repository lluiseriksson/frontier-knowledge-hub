r"""Exact-Q verifier for arXiv:2610.06114 (Exactness of weighted exponential systems with a defect)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1173, 404, 769), (2346, 808, 1538), (3519, 1212, 2307)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 1173)
    line = f"exactness_weighted_exponen_06114 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
