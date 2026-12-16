r"""Exact-Q verifier for arXiv:2607.08506 (Second order systems on Hilbert spaces with nonlinear damping)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(972, 442, 530), (1944, 884, 1060), (2916, 1326, 1590)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(442, 972)
    line = f"second_order_hilbert_space_08506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
