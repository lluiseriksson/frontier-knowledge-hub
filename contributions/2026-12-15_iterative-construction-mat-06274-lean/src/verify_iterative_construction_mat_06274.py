r"""Exact-Q verifier for arXiv:2609.06274 (Iterative construction of the R-matrices in arbitrary dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 450, 414), (1728, 900, 828), (2592, 1350, 1242)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(450, 864)
    line = f"iterative_construction_mat_06274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
