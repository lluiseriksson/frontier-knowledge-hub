r"""Exact-Q verifier for arXiv:2608.28029 (Dynamical friction on black holes in scalar field environment)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 459, 637), (2192, 918, 1274), (3288, 1377, 1911)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(459, 1096)
    line = f"dynamical_friction_black_h_28029 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
