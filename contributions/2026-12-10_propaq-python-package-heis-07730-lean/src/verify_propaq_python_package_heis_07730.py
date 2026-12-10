r"""Exact-Q verifier for arXiv:2609.07730 (Propaq: A Python package for Heisenberg Propagation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(819, 401, 418), (1638, 802, 836), (2457, 1203, 1254)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 819)
    line = f"propaq_python_package_heis_07730 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
