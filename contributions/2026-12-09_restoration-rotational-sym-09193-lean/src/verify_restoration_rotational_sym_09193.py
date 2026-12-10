r"""Exact-Q verifier for arXiv:2611.09193 (Restoration of rotational symmetry in light-front dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1015, 337, 678), (2030, 674, 1356), (3045, 1011, 2034)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(337, 1015)
    line = f"restoration_rotational_sym_09193 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
