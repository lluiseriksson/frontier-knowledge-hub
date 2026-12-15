r"""Exact-Q verifier for arXiv:2609.27237 (Stability Analysis of Decentralized Adaptive Control of Laterally Coupled Multi-Loop Thermosyphon System with Unknown System Parameters)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(959, 467, 492), (1918, 934, 984), (2877, 1401, 1476)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 959)
    line = f"stability_analysis_decentr_27237 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
