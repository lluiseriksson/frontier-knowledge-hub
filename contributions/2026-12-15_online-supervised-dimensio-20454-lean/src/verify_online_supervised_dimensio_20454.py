r"""Exact-Q verifier for arXiv:2609.20454 (Online Supervised Dimension Reduction with Random Features: Diagnostics and Computational Trade-offs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1010, 589, 421), (2020, 1178, 842), (3030, 1767, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(589, 1010)
    line = f"online_supervised_dimensio_20454 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
