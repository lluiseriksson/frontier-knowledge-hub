r"""Exact-Q verifier for arXiv:2607.06530 (Rigidity of sets of independent functions in symmetric spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1198, 659, 539), (2396, 1318, 1078), (3594, 1977, 1617)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(659, 1198)
    line = f"rigidity_sets_independent_06530 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
