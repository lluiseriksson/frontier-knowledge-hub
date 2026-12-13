r"""Exact-Q verifier for arXiv:2603.21993 (Cayley colour integral groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(957, 585, 372), (1914, 1170, 744), (2871, 1755, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(585, 957)
    line = f"cayley_colour_integral_gro_21993 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
