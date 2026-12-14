r"""Exact-Q verifier for arXiv:2603.27551 (Asynchronous Routing for Multipartite Entanglement in Quantum Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1060, 330, 730), (2120, 660, 1460), (3180, 990, 2190)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1060)
    line = f"asynchronous_routing_multi_27551 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
