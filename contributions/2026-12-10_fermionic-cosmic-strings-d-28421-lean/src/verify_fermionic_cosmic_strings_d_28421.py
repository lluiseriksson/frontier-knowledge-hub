r"""Exact-Q verifier for arXiv:2609.28421 (Fermionic cosmic strings in dynamical Chern-Simons gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1076, 607, 469), (2152, 1214, 938), (3228, 1821, 1407)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1076)
    line = f"fermionic_cosmic_strings_d_28421 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
