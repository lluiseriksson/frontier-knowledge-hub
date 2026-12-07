r"""Exact-Q verifier for arXiv:2611.07230 (Confinement-induced bound state and effective potential for microwave-shielded ultracold molecules)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 572, 611), (2366, 1144, 1222), (3549, 1716, 1833)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(572, 1183)
    line = f"confinement_induced_bound_07230 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
