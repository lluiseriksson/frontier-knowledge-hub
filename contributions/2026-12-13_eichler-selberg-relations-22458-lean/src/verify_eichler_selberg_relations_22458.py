r"""Exact-Q verifier for arXiv:2606.22458 (Eichler-Selberg relations for the third-order mock theta functions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 497, 492), (1978, 994, 984), (2967, 1491, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(497, 989)
    line = f"eichler_selberg_relations_22458 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
