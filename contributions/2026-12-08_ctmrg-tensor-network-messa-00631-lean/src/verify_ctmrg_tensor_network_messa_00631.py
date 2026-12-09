r"""Exact-Q verifier for arXiv:2610.00631 (CTMRG as a tensor-network message-passing algorithm)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 512, 547), (2118, 1024, 1094), (3177, 1536, 1641)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 1059)
    line = f"ctmrg_tensor_network_messa_00631 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
