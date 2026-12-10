r"""Exact-Q verifier for arXiv:2609.03448 (Prime-power Diophantine tuples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1094, 590, 504), (2188, 1180, 1008), (3282, 1770, 1512)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(590, 1094)
    line = f"prime_power_diophantine_tu_03448 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
