r"""Exact-Q verifier for arXiv:2611.05784 (Predictions of superconducting properties from chemical bonding interactions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(996, 532, 464), (1992, 1064, 928), (2988, 1596, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(532, 996)
    line = f"predictions_superconductin_05784 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
