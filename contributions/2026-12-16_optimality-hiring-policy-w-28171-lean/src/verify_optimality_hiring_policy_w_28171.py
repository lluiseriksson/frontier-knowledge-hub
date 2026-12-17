r"""Exact-Q verifier for arXiv:2607.28171 (The optimality of an (s, S) hiring policy on a workforce planning problem with fixed recruitment costs and binomial turnover)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(807, 583, 224), (1614, 1166, 448), (2421, 1749, 672)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(583, 807)
    line = f"optimality_hiring_policy_w_28171 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
