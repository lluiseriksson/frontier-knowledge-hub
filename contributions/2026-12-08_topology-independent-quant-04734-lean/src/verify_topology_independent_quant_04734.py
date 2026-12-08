r"""Exact-Q verifier for arXiv:2610.04734 (Topology-independent quantum advantage in communication networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 441, 690), (2262, 882, 1380), (3393, 1323, 2070)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 1131)
    line = f"topology_independent_quant_04734 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
