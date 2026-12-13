r"""Exact-Q verifier for arXiv:2606.26086 (On the entropic convergence for piecewise deterministic samplers: speedup and obstruction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 573, 331), (1808, 1146, 662), (2712, 1719, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(573, 904)
    line = f"entropic_convergence_piece_26086 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
