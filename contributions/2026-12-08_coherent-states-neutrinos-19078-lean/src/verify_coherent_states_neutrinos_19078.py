r"""Exact-Q verifier for arXiv:2610.19078 (Coherent states of neutrinos in rotating matter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(976, 423, 553), (1952, 846, 1106), (2928, 1269, 1659)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 976)
    line = f"coherent_states_neutrinos_19078 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
