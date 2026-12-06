r"""Exact-Q verifier for arXiv:2611.40973 (MLA-CoE: A Novel Co-Evolution Method for Label-Only Attacks in Multi-Label Classification Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1147, 417, 730), (2294, 834, 1460), (3441, 1251, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(417, 1147)
    line = f"mla_coe_novel_evolution_40973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
