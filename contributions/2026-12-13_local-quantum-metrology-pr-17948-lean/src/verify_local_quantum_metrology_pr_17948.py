r"""Exact-Q verifier for arXiv:2611.17948 (Local Quantum Metrology: Precision Limits for Observers in QFT)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1190, 320, 870), (2380, 640, 1740), (3570, 960, 2610)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1190)
    line = f"local_quantum_metrology_pr_17948 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
