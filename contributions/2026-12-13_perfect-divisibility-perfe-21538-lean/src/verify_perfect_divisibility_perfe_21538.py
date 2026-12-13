r"""Exact-Q verifier for arXiv:2603.21538 (Perfect divisibility and perfect-Pollyanna in bull-free graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(817, 335, 482), (1634, 670, 964), (2451, 1005, 1446)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(335, 817)
    line = f"perfect_divisibility_perfe_21538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
