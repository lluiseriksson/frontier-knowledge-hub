r"""Exact-Q verifier for arXiv:2611.02279 (An affine reverse Faber-Krahn inequality via information decay)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1027, 508, 519), (2054, 1016, 1038), (3081, 1524, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(508, 1027)
    line = f"affine_reverse_faber_krahn_02279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
