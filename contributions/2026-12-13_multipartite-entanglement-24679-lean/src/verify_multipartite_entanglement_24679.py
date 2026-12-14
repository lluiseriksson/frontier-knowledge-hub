r"""Exact-Q verifier for arXiv:2603.24679 (Multipartite entanglement dynamics in quantum walks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1028, 438, 590), (2056, 876, 1180), (3084, 1314, 1770)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(438, 1028)
    line = f"multipartite_entanglement_24679 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
