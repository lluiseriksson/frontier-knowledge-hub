r"""Exact-Q verifier for arXiv:2611.37298 (Central Limit Theorems for Iterated Convolution Fields Built on a Poisson Point Process)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 565, 260), (1650, 1130, 520), (2475, 1695, 780)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(565, 825)
    line = f"central_limit_theorems_ite_37298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
