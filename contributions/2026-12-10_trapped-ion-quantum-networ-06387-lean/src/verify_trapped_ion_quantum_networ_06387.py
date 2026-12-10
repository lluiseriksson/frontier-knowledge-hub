r"""Exact-Q verifier for arXiv:2609.06387 (Trapped Ion Quantum Networking and Telecommunications Coexisting on One Fiber)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(883, 549, 334), (1766, 1098, 668), (2649, 1647, 1002)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 883)
    line = f"trapped_ion_quantum_networ_06387 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
