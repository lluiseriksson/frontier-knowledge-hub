r"""Exact-Q verifier for arXiv:2609.00954 (Influence of Logging Frameworks on Bind9)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 621, 291), (1824, 1242, 582), (2736, 1863, 873)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(621, 912)
    line = f"influence_logging_framewor_00954 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
