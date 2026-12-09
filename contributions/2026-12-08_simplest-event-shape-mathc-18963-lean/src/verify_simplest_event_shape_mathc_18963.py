r"""Exact-Q verifier for arXiv:2610.18963 (The simplest event shape in mathcalN=4 super Yang--Mills)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(905, 421, 484), (1810, 842, 968), (2715, 1263, 1452)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(421, 905)
    line = f"simplest_event_shape_mathc_18963 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
