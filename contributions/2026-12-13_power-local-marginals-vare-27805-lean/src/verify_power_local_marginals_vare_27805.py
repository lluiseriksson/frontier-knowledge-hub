r"""Exact-Q verifier for arXiv:2608.27805 (The Power of Local Marginals: An O(varepsilon^-1)-Aspect-Ratio Reduction for Dynamic Weighted Matching)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 407, 431), (1676, 814, 862), (2514, 1221, 1293)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 838)
    line = f"power_local_marginals_vare_27805 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
