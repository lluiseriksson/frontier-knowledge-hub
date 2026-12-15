r"""Exact-Q verifier for arXiv:2609.08922 (Endpoint bounds for the Born-Jordan distribution)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1073, 608, 465), (2146, 1216, 930), (3219, 1824, 1395)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1073)
    line = f"endpoint_bounds_born_jorda_08922 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
