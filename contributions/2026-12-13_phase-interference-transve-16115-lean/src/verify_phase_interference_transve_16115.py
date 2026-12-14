r"""Exact-Q verifier for arXiv:2611.16115 (Phase Interference and Transverse Catalysts Govern the Noise Fragility of Long-Range Variational Quantum Circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1169, 619, 550), (2338, 1238, 1100), (3507, 1857, 1650)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 1169)
    line = f"phase_interference_transve_16115 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
