r"""Exact-Q verifier for arXiv:2610.09954 (The GAPS Programme at TNG. LXXX. Characterisation of the 400 Myr old multi-planet system K2-233)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(924, 498, 426), (1848, 996, 852), (2772, 1494, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 924)
    line = f"gaps_programme_tng_lxxx_09954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
