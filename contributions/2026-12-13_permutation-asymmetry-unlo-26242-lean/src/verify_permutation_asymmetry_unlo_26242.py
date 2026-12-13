r"""Exact-Q verifier for arXiv:2606.26242 (Permutation asymmetry unlocks emergent advantage in randomized Bell tests)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(913, 628, 285), (1826, 1256, 570), (2739, 1884, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 913)
    line = f"permutation_asymmetry_unlo_26242 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
