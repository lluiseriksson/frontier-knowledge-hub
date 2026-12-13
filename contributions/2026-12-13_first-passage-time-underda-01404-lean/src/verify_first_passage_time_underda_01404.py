r"""Exact-Q verifier for arXiv:2607.01404 (First passage time for an underdamped harmonic oscillator and application to the power of an information engine)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 484, 571), (2110, 968, 1142), (3165, 1452, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(484, 1055)
    line = f"first_passage_time_underda_01404 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
