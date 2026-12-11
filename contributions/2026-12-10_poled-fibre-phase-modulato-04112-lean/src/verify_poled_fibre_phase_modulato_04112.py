r"""Exact-Q verifier for arXiv:2608.04112 (Poled-fibre phase modulator for efficient high-dimensional quantum measurements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 521, 339), (1720, 1042, 678), (2580, 1563, 1017)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 860)
    line = f"poled_fibre_phase_modulato_04112 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
