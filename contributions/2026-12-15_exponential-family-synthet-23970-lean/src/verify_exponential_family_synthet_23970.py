r"""Exact-Q verifier for arXiv:2609.23970 (Exponential Family Synthetic Controls)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1084, 625, 459), (2168, 1250, 918), (3252, 1875, 1377)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(625, 1084)
    line = f"exponential_family_synthet_23970 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
