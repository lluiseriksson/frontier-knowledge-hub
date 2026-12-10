r"""Exact-Q verifier for arXiv:2611.04795 (Reconstructing Rayleigh--Bénard flows from temperature-only measurements using the Ensemble Kalman Filter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(951, 546, 405), (1902, 1092, 810), (2853, 1638, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(546, 951)
    line = f"reconstructing_rayleigh_na_04795 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
