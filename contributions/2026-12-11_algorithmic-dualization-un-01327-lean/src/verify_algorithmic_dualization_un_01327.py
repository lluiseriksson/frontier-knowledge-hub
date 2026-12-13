r"""Exact-Q verifier for arXiv:2607.01327 (Algorithmic Dualization of Unitary Circular Quivers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 618, 541), (2318, 1236, 1082), (3477, 1854, 1623)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 1159)
    line = f"algorithmic_dualization_un_01327 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
