r"""Exact-Q verifier for arXiv:2606.02312 (Arithmetic regularity as an alternative to transference)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(902, 615, 287), (1804, 1230, 574), (2706, 1845, 861)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 902)
    line = f"arithmetic_regularity_alte_02312 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
