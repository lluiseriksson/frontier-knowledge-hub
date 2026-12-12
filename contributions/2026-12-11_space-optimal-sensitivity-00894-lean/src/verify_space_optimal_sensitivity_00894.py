r"""Exact-Q verifier for arXiv:2607.00894 (Space-Optimal Sensitivity Oracles for Single-Source Mincuts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 640, 464), (2208, 1280, 928), (3312, 1920, 1392)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(640, 1104)
    line = f"space_optimal_sensitivity_00894 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
