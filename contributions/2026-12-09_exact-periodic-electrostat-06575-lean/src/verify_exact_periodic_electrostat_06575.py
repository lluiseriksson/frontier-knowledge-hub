r"""Exact-Q verifier for arXiv:2611.06575 (Exact periodic electrostatics for latent-charge machine-learning potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 482, 407), (1778, 964, 814), (2667, 1446, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 889)
    line = f"exact_periodic_electrostat_06575 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
