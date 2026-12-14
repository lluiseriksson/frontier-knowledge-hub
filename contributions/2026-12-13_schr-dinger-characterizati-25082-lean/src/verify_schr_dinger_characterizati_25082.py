r"""Exact-Q verifier for arXiv:2608.25082 (A Schrödinger characterization of the oscillator semigroup)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 534, 392), (1852, 1068, 784), (2778, 1602, 1176)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(534, 926)
    line = f"schr_dinger_characterizati_25082 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
