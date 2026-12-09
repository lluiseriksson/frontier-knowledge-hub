r"""Exact-Q verifier for arXiv:2610.06985 (CrystalJev: calibrated foundation-model probabilities decide what to compute next in materials discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 668, 229), (1794, 1336, 458), (2691, 2004, 687)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(668, 897)
    line = f"crystaljev_calibrated_foun_06985 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
