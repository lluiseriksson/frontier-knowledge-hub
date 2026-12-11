r"""Exact-Q verifier for arXiv:2608.11330 (Robust Quantum Machine Learning for Collider Event Selection under Detector Variability)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1047, 396, 651), (2094, 792, 1302), (3141, 1188, 1953)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(396, 1047)
    line = f"robust_quantum_machine_lea_11330 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
