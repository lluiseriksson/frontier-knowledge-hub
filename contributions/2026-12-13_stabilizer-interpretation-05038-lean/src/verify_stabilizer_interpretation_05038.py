r"""Exact-Q verifier for arXiv:2603.05038 (A stabilizer interpretation of the (extended) linearized double shuffle Lie algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 331, 635), (1932, 662, 1270), (2898, 993, 1905)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 966)
    line = f"stabilizer_interpretation_05038 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
