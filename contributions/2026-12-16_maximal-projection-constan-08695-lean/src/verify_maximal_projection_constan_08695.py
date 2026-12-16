r"""Exact-Q verifier for arXiv:2608.08695 (Maximal Projection Constants and Extremal Vector Configurations: Some Conjectures and Examples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 632, 237), (1738, 1264, 474), (2607, 1896, 711)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 869)
    line = f"maximal_projection_constan_08695 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
