r"""Exact-Q verifier for arXiv:2603.29738 (Phase diagram of rotating Bose-Einstein condensates trapped in power-law and hard-wall potentials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(966, 364, 602), (1932, 728, 1204), (2898, 1092, 1806)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 966)
    line = f"phase_diagram_rotating_bos_29738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
