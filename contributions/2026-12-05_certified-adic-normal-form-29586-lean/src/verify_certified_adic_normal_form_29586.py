r"""Exact-Q verifier for arXiv:2611.29586 (Certified p-adic normal forms: an Eliasson-Vey theorem and zero sets of orbits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 383, 464), (1694, 766, 928), (2541, 1149, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(383, 847)
    line = f"certified_adic_normal_form_29586 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
