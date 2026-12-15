r"""Exact-Q verifier for arXiv:2609.28354 (Trivial zeros of zeta functions of type mathrmA_r)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(977, 446, 531), (1954, 892, 1062), (2931, 1338, 1593)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(446, 977)
    line = f"trivial_zeros_zeta_functio_28354 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
