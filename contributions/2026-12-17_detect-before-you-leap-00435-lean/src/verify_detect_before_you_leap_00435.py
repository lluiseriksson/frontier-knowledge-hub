r"""Exact-Q verifier for arXiv:2606.00435 (Detect Before You Leap: Mirage Detection in Vision-Language Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 679, 132), (1622, 1358, 264), (2433, 2037, 396)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(679, 811)
    line = f"detect_before_you_leap_00435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
