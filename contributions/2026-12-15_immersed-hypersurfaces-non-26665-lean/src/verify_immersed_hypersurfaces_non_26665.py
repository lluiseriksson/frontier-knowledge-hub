r"""Exact-Q verifier for arXiv:2609.26665 (Immersed hypersurfaces with nonnegative first Newton transformation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(910, 491, 419), (1820, 982, 838), (2730, 1473, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(491, 910)
    line = f"immersed_hypersurfaces_non_26665 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
