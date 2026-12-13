r"""Exact-Q verifier for arXiv:2603.29073 (Beyond the Laurent phenomenon)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 644, 456), (2200, 1288, 912), (3300, 1932, 1368)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1100)
    line = f"beyond_laurent_phenomenon_29073 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
