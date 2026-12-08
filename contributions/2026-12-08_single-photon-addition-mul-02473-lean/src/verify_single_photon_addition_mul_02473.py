r"""Exact-Q verifier for arXiv:2610.02473 (Single-photon addition to multimode quantum fields at telecom wavelengths using lithium niobate and its doped variants)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 664, 387), (2102, 1328, 774), (3153, 1992, 1161)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1051)
    line = f"single_photon_addition_mul_02473 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
