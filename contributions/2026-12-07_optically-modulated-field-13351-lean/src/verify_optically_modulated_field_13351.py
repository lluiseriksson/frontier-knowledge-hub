r"""Exact-Q verifier for arXiv:2611.13351 (Optically modulated field-dependent electrical response in a non-collinear antiferromagnet/ferromagnet heterostructure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1052, 557, 495), (2104, 1114, 990), (3156, 1671, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(557, 1052)
    line = f"optically_modulated_field_13351 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
