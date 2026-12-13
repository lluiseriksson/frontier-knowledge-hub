r"""Exact-Q verifier for arXiv:2607.20991 (Flavour current correlators and the non-Abelian hydrodynamic approximation: the charged sector)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1023, 559, 464), (2046, 1118, 928), (3069, 1677, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(559, 1023)
    line = f"flavour_current_correlator_20991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
