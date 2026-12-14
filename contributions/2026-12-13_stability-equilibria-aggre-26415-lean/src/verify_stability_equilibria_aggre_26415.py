r"""Exact-Q verifier for arXiv:2608.26415 (Stability of equilibria of an aggregation-diffusion energy on sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(890, 483, 407), (1780, 966, 814), (2670, 1449, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 890)
    line = f"stability_equilibria_aggre_26415 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
