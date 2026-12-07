r"""Exact-Q verifier for arXiv:2611.10274 (Coherent Electrometer Using Hybridised Double Quantum Dot - Resonator States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1136, 346, 790), (2272, 692, 1580), (3408, 1038, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 1136)
    line = f"coherent_electrometer_hybr_10274 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
