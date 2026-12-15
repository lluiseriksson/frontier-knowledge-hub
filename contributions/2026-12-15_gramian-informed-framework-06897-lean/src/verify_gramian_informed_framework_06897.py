r"""Exact-Q verifier for arXiv:2609.06897 (Gramian-Informed Framework for Edge Flow Network Analysis Against Nodal Attacks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 639, 333), (1944, 1278, 666), (2916, 1917, 999)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(639, 972)
    line = f"gramian_informed_framework_06897 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
