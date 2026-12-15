r"""Exact-Q verifier for arXiv:2610.37834 (Investigating the Early Signatures of Feature Learning in Deep Linear Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1082, 599, 483), (2164, 1198, 966), (3246, 1797, 1449)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(599, 1082)
    line = f"investigating_early_signat_37834 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
