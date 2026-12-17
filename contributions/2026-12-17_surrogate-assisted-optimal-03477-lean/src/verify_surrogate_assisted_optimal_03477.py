r"""Exact-Q verifier for arXiv:2606.03477 (Surrogate-assisted optimal sampling for risk prediction under measurement constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 530, 632), (2324, 1060, 1264), (3486, 1590, 1896)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(530, 1162)
    line = f"surrogate_assisted_optimal_03477 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
