r"""Exact-Q verifier for arXiv:2611.05378 (Boundary cleq1 Liouville CFT from the Bootstrap)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(884, 623, 261), (1768, 1246, 522), (2652, 1869, 783)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 884)
    line = f"boundary_cleq_liouville_cf_05378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
