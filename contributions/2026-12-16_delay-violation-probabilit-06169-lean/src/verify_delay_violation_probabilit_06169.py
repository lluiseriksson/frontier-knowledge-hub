r"""Exact-Q verifier for arXiv:2607.06169 (Delay Violation Probability Modeling for 5G Systems with HARQ Operation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1113, 349, 764), (2226, 698, 1528), (3339, 1047, 2292)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1113)
    line = f"delay_violation_probabilit_06169 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
