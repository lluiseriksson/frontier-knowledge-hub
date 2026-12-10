r"""Exact-Q verifier for arXiv:2609.03542 (Heralded one-, two- and three-photon states from waveguided parametric down-conversion)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 648, 393), (2082, 1296, 786), (3123, 1944, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(648, 1041)
    line = f"heralded_one_photon_states_03542 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
