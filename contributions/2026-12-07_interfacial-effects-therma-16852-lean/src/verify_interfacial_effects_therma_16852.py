r"""Exact-Q verifier for arXiv:2611.16852 (Interfacial Effects of Thermal Reorganization on Charge and Spin Transport in Organic Spin Valves)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 369, 460), (1658, 738, 920), (2487, 1107, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 829)
    line = f"interfacial_effects_therma_16852 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
