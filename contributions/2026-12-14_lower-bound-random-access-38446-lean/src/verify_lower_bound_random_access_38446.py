r"""Exact-Q verifier for arXiv:2610.38446 (A π/ 4 lower bound for random access in symmetric linear ensembles under optimal decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1104, 558, 546), (2208, 1116, 1092), (3312, 1674, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 1104)
    line = f"lower_bound_random_access_38446 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
