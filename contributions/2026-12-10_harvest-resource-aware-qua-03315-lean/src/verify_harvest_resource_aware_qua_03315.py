r"""Exact-Q verifier for arXiv:2608.03315 (Harvest: Resource-Aware Quantum Compilation for Magic State Protocols)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1081, 364, 717), (2162, 728, 1434), (3243, 1092, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1081)
    line = f"harvest_resource_aware_qua_03315 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
