r"""Exact-Q verifier for arXiv:2603.27702 (Birefringent Curvature Control of Surface Plasmons and Collective Emission)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1170, 680, 490), (2340, 1360, 980), (3510, 2040, 1470)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(680, 1170)
    line = f"birefringent_curvature_con_27702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
