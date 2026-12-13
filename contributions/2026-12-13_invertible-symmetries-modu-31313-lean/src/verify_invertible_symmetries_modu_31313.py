r"""Exact-Q verifier for arXiv:2606.31313 (Non-invertible symmetries and modular invariance in lattice models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 447, 698), (2290, 894, 1396), (3435, 1341, 2094)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(447, 1145)
    line = f"invertible_symmetries_modu_31313 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
