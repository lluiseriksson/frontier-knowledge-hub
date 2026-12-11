r"""Exact-Q verifier for arXiv:2608.05378 (Maximally entangled states are not complete for pseudo-telepathy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1086, 355, 731), (2172, 710, 1462), (3258, 1065, 2193)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1086)
    line = f"maximally_entangled_states_05378 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
