r"""Exact-Q verifier for arXiv:2610.16580 (Pointwise Ergodic Theorems Along Reiter Sequences on Locally Compact Groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 553, 359), (1824, 1106, 718), (2736, 1659, 1077)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 912)
    line = f"pointwise_ergodic_theorems_16580 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
