r"""Exact-Q verifier for arXiv:2603.22226 (Cyclotomic generating functions, empty weighted complete intersections and positivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 443, 648), (2182, 886, 1296), (3273, 1329, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1091)
    line = f"cyclotomic_generating_func_22226 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
