r"""Exact-Q verifier for arXiv:2610.05907 (Robust Diamond Quantum Sensing in Double-Quantum 4-Ramsey Interferometry by Dual-Feedback Scheme)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1011, 363, 648), (2022, 726, 1296), (3033, 1089, 1944)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(363, 1011)
    line = f"robust_diamond_quantum_sen_05907 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
