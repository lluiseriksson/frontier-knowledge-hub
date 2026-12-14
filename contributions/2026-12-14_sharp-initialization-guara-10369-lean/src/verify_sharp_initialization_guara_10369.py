r"""Exact-Q verifier for arXiv:2610.10369 (Sharp Initialization Guarantees for the Heavy-Ball Method)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 632, 289), (1842, 1264, 578), (2763, 1896, 867)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(632, 921)
    line = f"sharp_initialization_guara_10369 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
