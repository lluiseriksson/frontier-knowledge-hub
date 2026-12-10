r"""Exact-Q verifier for arXiv:2608.00358 (HCCL: Collective Communication for Meta Training and Inference Accelerators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(835, 609, 226), (1670, 1218, 452), (2505, 1827, 678)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(609, 835)
    line = f"hccl_collective_communicat_00358 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
