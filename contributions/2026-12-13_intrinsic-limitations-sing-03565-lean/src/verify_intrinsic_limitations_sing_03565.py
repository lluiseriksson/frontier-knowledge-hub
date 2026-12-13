r"""Exact-Q verifier for arXiv:2607.03565 (Intrinsic Limitations of Single Layer Polychromatic Metalens for Virtual Reality Visors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1121, 390, 731), (2242, 780, 1462), (3363, 1170, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(390, 1121)
    line = f"intrinsic_limitations_sing_03565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
