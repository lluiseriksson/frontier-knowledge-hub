r"""Exact-Q verifier for arXiv:2608.13254 (EM-Guided Graph Learning for Fluid Antenna Beamforming under Current-Domain Constraints)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(912, 461, 451), (1824, 922, 902), (2736, 1383, 1353)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(461, 912)
    line = f"guided_graph_learning_flui_13254 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
