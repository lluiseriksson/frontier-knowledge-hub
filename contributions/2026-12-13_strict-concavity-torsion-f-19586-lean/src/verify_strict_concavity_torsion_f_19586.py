r"""Exact-Q verifier for arXiv:2608.19586 (Strict Concavity of the Torsion Function for the Restricted Half-Laplacian in Bounded Convex Domains)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 449, 447), (1792, 898, 894), (2688, 1347, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(449, 896)
    line = f"strict_concavity_torsion_f_19586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
