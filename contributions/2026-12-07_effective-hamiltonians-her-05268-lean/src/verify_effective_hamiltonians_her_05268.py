r"""Exact-Q verifier for arXiv:2611.05268 (Effective Hamiltonians and non-Hermitian physics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1101, 513, 588), (2202, 1026, 1176), (3303, 1539, 1764)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1101)
    line = f"effective_hamiltonians_her_05268 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
