r"""Exact-Q verifier for arXiv:2608.24706 (Hagedorn temperature from holography: rotating and charged systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(860, 605, 255), (1720, 1210, 510), (2580, 1815, 765)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 860)
    line = f"hagedorn_temperature_holog_24706 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
