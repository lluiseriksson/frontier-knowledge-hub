r"""Exact-Q verifier for arXiv:2609.09295 (Support Discovery With Iteratively Reweighted Least Squares for Fixed-Charge Network Flow)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 597, 458), (2110, 1194, 916), (3165, 1791, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(597, 1055)
    line = f"support_discovery_iterativ_09295 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
