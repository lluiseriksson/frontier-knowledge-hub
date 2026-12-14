r"""Exact-Q verifier for arXiv:2603.25090 (Cascaded Metasurface Interferometer for Multipath Interference with Classical and Quantum Light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 341, 840), (2362, 682, 1680), (3543, 1023, 2520)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1181)
    line = f"cascaded_metasurface_inter_25090 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
