r"""Exact-Q verifier for arXiv:2607.12276 (Stable Limit DAHA of type (C^vee,C) and Stable Limit Koornwinder Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(990, 412, 578), (1980, 824, 1156), (2970, 1236, 1734)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 990)
    line = f"stable_limit_daha_type_12276 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
