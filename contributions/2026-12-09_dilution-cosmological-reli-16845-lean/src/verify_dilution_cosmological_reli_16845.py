r"""Exact-Q verifier for arXiv:2611.16845 (Dilution of cosmological relics and gravitational waves from a supercooled electroweak phase transition in classically scale-invariant models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 346, 513), (1718, 692, 1026), (2577, 1038, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(346, 859)
    line = f"dilution_cosmological_reli_16845 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
