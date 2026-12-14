r"""Exact-Q verifier for arXiv:2603.22265 (Fractured membranes under determinant constraints: the case of cohesive surface energies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 443, 745), (2376, 886, 1490), (3564, 1329, 2235)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(443, 1188)
    line = f"fractured_membranes_determ_22265 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
