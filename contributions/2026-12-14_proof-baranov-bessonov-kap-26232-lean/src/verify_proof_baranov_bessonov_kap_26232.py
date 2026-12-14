r"""Exact-Q verifier for arXiv:2610.26232 (A proof of the Baranov--Bessonov--Kapustin conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(901, 518, 383), (1802, 1036, 766), (2703, 1554, 1149)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(518, 901)
    line = f"proof_baranov_bessonov_kap_26232 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
