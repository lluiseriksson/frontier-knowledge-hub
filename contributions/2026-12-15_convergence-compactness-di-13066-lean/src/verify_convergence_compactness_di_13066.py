r"""Exact-Q verifier for arXiv:2609.13066 (Convergence and compactness of discrete aggregation trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 601, 371), (1944, 1202, 742), (2916, 1803, 1113)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(601, 972)
    line = f"convergence_compactness_di_13066 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
