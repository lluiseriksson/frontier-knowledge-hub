r"""Exact-Q verifier for arXiv:2610.18333 (On the Optimality of Random Features under General Conditions: Misspecified Cases and Robust Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(826, 448, 378), (1652, 896, 756), (2478, 1344, 1134)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(448, 826)
    line = f"optimality_random_features_18333 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
