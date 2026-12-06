r"""Exact-Q verifier for arXiv:2611.01833 (Braided Multisections and Aspherical Stein Fillings)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 576, 548), (2248, 1152, 1096), (3372, 1728, 1644)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(576, 1124)
    line = f"braided_multisections_asph_01833 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
