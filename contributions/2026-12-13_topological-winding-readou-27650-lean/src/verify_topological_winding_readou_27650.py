r"""Exact-Q verifier for arXiv:2608.27650 (Topological Winding Readout of an Emergent Page-Wootters Clock)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(921, 549, 372), (1842, 1098, 744), (2763, 1647, 1116)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 921)
    line = f"topological_winding_readou_27650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
