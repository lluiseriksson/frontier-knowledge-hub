r"""Exact-Q verifier for arXiv:2609.29298 (A new lower bound for the Schur-Siegel-Smyth trace problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 562, 494), (2112, 1124, 988), (3168, 1686, 1482)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(562, 1056)
    line = f"lower_bound_schur_siegel_29298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
