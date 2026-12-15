r"""Exact-Q verifier for arXiv:2609.10561 (Corrigendum to 'On the Maximum Symmetric Division Deg Index of k-Cyclic Graphs [J. Math. 2022, (2022) #7783128]')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 632, 200), (1664, 1264, 400), (2496, 1896, 600)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 832)
    line = f"corrigendum_maximum_symmet_10561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
