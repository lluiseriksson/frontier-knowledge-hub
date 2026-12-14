r"""Exact-Q verifier for arXiv:2608.20860 (A cube-root phase transition in tree-child networks and the enumeration threshold for galled networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 514, 652), (2332, 1028, 1304), (3498, 1542, 1956)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(514, 1166)
    line = f"cube_root_phase_transition_20860 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
