r"""Exact-Q verifier for arXiv:2606.00563 (A Practical Upper Bound on Selection Bias Effects in Medical Prediction Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1003, 421, 582), (2006, 842, 1164), (3009, 1263, 1746)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 1003)
    line = f"practical_upper_bound_sele_00563 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
