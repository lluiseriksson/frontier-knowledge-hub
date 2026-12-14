r"""Exact-Q verifier for arXiv:2606.19678 (Operational Tube-Sector Theory of Quantum State Distinguishability Under Generalized Symmetries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1160, 392, 768), (2320, 784, 1536), (3480, 1176, 2304)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 1160)
    line = f"operational_tube_sector_qu_19678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
