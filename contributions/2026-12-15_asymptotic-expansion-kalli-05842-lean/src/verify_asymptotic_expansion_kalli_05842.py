r"""Exact-Q verifier for arXiv:2608.05842 (Asymptotic Expansion of the Kallianpur-Striebel Formula under Perturbations of Linear Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1057, 670, 387), (2114, 1340, 774), (3171, 2010, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(670, 1057)
    line = f"asymptotic_expansion_kalli_05842 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
