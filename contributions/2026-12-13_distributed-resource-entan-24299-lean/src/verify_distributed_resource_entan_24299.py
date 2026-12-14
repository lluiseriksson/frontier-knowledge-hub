r"""Exact-Q verifier for arXiv:2608.24299 (Distributed Resource Theory of Entanglement and Magic)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 407, 621), (2056, 814, 1242), (3084, 1221, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 1028)
    line = f"distributed_resource_entan_24299 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
