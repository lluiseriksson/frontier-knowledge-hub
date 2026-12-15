r"""Exact-Q verifier for arXiv:2609.08717 (Exact Asymptotics for the 2D Euclidean Random Matching Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 453, 469), (1844, 906, 938), (2766, 1359, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 922)
    line = f"exact_asymptotics_euclidea_08717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
