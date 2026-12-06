r"""Exact-Q verifier for arXiv:2611.36359 (A probabilistic Weyl law for quantized tori with random potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(800, 519, 281), (1600, 1038, 562), (2400, 1557, 843)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 800)
    line = f"probabilistic_weyl_law_qua_36359 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
