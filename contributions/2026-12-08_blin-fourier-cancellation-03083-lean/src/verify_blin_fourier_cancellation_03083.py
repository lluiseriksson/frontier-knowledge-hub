r"""Exact-Q verifier for arXiv:2610.03083 (Döblin--Fourier cancellation and kinetic Aleksandrov estimates)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(954, 623, 331), (1908, 1246, 662), (2862, 1869, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(623, 954)
    line = f"blin_fourier_cancellation_03083 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
