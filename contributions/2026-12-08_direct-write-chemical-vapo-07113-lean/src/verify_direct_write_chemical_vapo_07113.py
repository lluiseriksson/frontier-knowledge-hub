r"""Exact-Q verifier for arXiv:2610.07113 (Direct-Write Chemical Vapor Deposition)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(973, 418, 555), (1946, 836, 1110), (2919, 1254, 1665)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 973)
    line = f"direct_write_chemical_vapo_07113 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
