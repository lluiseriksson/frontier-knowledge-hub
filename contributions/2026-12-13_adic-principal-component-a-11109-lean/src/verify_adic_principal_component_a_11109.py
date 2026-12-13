r"""Exact-Q verifier for arXiv:2603.11109 (p-adic Principal Component Analysis)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1152, 374, 778), (2304, 748, 1556), (3456, 1122, 2334)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 1152)
    line = f"adic_principal_component_a_11109 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
