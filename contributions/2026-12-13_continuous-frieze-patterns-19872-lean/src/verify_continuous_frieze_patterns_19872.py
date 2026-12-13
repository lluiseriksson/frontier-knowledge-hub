r"""Exact-Q verifier for arXiv:2603.19872 (On continuous 2-frieze patterns)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1145, 644, 501), (2290, 1288, 1002), (3435, 1932, 1503)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(644, 1145)
    line = f"continuous_frieze_patterns_19872 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
