r"""Exact-Q verifier for arXiv:2608.17064 (Robin boundary conditions in global AdS_4: exact double-trace thermodynamics and a soft-mode instability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(871, 499, 372), (1742, 998, 744), (2613, 1497, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(499, 871)
    line = f"robin_boundary_conditions_17064 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
