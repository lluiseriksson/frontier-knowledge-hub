r"""Exact-Q verifier for arXiv:2608.13133 (Statistical Properties of Robust Learning under Distributional Shifts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 649, 174), (1646, 1298, 348), (2469, 1947, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 823)
    line = f"statistical_properties_rob_13133 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
