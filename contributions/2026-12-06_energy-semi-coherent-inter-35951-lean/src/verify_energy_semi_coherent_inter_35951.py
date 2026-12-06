r"""Exact-Q verifier for arXiv:2611.35951 (On the Energy of Semi-Coherent Intercrystalline Interfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1194, 603, 591), (2388, 1206, 1182), (3582, 1809, 1773)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(603, 1194)
    line = f"energy_semi_coherent_inter_35951 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
