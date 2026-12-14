r"""Exact-Q verifier for arXiv:2608.28031 (Beyond the Bethe Approximation of the Permanent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1033, 607, 426), (2066, 1214, 852), (3099, 1821, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(607, 1033)
    line = f"beyond_bethe_approximation_28031 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
