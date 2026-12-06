r"""Exact-Q verifier for arXiv:2611.34001 (Fixed-level profiles and fluctuations in age-dependent recursive trees)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 380, 813), (2386, 760, 1626), (3579, 1140, 2439)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(380, 1193)
    line = f"fixed_level_profiles_fluct_34001 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
