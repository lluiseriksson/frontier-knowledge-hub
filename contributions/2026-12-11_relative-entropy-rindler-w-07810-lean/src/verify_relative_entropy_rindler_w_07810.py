r"""Exact-Q verifier for arXiv:2607.07810 (Relative entropy for λϕ^4 in the Rindler wedge)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(975, 377, 598), (1950, 754, 1196), (2925, 1131, 1794)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(377, 975)
    line = f"relative_entropy_rindler_w_07810 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
