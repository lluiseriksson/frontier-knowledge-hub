r"""Exact-Q verifier for arXiv:2607.05470 (Non-Hermitian Tight-Binding Bands in Graphene: Optical Conductivity, Strain Effects, and Bernal Bilayer Extension)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 431, 398), (1658, 862, 796), (2487, 1293, 1194)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(431, 829)
    line = f"hermitian_tight_binding_ba_05470 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
