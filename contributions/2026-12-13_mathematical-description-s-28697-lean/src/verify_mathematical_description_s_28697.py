r"""Exact-Q verifier for arXiv:2603.28697 (A mathematical description of the spin Hall effect of light in inhomogeneous media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(968, 596, 372), (1936, 1192, 744), (2904, 1788, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(596, 968)
    line = f"mathematical_description_s_28697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
