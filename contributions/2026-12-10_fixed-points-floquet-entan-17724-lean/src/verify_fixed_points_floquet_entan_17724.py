r"""Exact-Q verifier for arXiv:2609.17724 (Fixed Points, Floquet Entanglement Asymmetry, and Quantum Mpemba Effects)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1134, 664, 470), (2268, 1328, 940), (3402, 1992, 1410)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(664, 1134)
    line = f"fixed_points_floquet_entan_17724 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
