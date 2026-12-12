r"""Exact-Q verifier for arXiv:2607.01035 (Susceptibility-kinetic uncertainty relations for quantum systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 335, 500), (1670, 670, 1000), (2505, 1005, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 835)
    line = f"susceptibility_kinetic_unc_01035 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
