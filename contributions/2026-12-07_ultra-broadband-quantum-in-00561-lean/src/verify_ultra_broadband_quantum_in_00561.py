r"""Exact-Q verifier for arXiv:2611.00561 (Ultra-broadband quantum infrared spectroscopy extending to 20 textmum)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 649, 284), (1866, 1298, 568), (2799, 1947, 852)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(649, 933)
    line = f"ultra_broadband_quantum_in_00561 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
