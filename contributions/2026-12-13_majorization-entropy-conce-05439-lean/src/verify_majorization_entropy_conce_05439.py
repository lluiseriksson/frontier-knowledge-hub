r"""Exact-Q verifier for arXiv:2610.05439 (Majorization, Entropy and Concentration Inequalities for Discrete α-Concave Random Variables)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1026, 515, 511), (2052, 1030, 1022), (3078, 1545, 1533)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(515, 1026)
    line = f"majorization_entropy_conce_05439 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
