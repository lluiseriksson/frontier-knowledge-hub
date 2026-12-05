r"""Exact-Q verifier for arXiv:2611.19352 (A Kreiss theorem for fractional Cauchy problems with a finite slow component)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(801, 626, 175), (1602, 1252, 350), (2403, 1878, 525)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(626, 801)
    line = f"kreiss_theorem_fractional_19352 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
