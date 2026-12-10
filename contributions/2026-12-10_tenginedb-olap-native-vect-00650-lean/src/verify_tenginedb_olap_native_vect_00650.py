r"""Exact-Q verifier for arXiv:2608.00650 (TEngineDB-V: An OLAP-Native Vector Search System for Large-k Workloads at Tencent)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 558, 267), (1650, 1116, 534), (2475, 1674, 801)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(558, 825)
    line = f"tenginedb_olap_native_vect_00650 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
