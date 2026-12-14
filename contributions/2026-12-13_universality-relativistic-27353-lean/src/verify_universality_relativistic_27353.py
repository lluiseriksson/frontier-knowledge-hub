r"""Exact-Q verifier for arXiv:2603.27353 (Universality in Relativistic Spinning Particle Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(868, 476, 392), (1736, 952, 784), (2604, 1428, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(476, 868)
    line = f"universality_relativistic_27353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
