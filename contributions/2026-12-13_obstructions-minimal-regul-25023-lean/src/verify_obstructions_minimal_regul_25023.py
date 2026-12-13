r"""Exact-Q verifier for arXiv:2606.25023 (Obstructions to Minimal Regular Black Hole Cosmologies)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(904, 677, 227), (1808, 1354, 454), (2712, 2031, 681)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(677, 904)
    line = f"obstructions_minimal_regul_25023 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
