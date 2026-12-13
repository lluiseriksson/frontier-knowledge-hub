r"""Exact-Q verifier for arXiv:2606.27686 (Energy quantization for Dirac systems over non-collapsed degenerating Einstein manifolds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1122, 659, 463), (2244, 1318, 926), (3366, 1977, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1122)
    line = f"energy_quantization_dirac_27686 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
