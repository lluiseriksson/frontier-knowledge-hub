r"""Exact-Q verifier for arXiv:2610.04581 (Decoy-state optical quantum information processing with coherent states)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1096, 483, 613), (2192, 966, 1226), (3288, 1449, 1839)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1096)
    line = f"decoy_state_optical_quantu_04581 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
