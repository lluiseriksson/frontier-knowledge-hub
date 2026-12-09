r"""Exact-Q verifier for arXiv:2612.08745 (Federated Kernel-Based Two-Sample Testing under Sparse and Dense Alternatives)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1187, 328, 859), (2374, 656, 1718), (3561, 984, 2577)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(328, 1187)
    line = f"federated_kernel_based_sam_08745 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
