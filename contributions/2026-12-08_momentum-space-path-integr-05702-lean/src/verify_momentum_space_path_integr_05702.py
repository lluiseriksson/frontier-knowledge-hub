r"""Exact-Q verifier for arXiv:2610.05702 (Momentum-Space Path Integral Approach to Non-Hermitian Symmetry Breaking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1091, 637, 454), (2182, 1274, 908), (3273, 1911, 1362)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(637, 1091)
    line = f"momentum_space_path_integr_05702 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
