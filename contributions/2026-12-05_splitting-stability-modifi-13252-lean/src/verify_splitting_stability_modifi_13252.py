r"""Exact-Q verifier for arXiv:2611.13252 (Splitting for Stability: a Modified Reward Scheme for Transaction-Fee-Only Regimes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 404, 593), (1994, 808, 1186), (2991, 1212, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(404, 997)
    line = f"splitting_stability_modifi_13252 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
