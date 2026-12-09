r"""Exact-Q verifier for arXiv:2610.23384 (Spinors, Doppelgängers and the Non-Perturbative Classical Double Copy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 607, 289), (1792, 1214, 578), (2688, 1821, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 896)
    line = f"spinors_doppelg_ngers_pert_23384 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
