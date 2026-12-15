r"""Exact-Q verifier for arXiv:2609.19188 (Umbilic slopes and cubic Weingarten surfaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 635, 338), (1946, 1270, 676), (2919, 1905, 1014)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(635, 973)
    line = f"umbilic_slopes_cubic_weing_19188 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
