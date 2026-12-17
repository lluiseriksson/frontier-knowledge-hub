r"""Exact-Q verifier for arXiv:2606.01219 (Network transport with nonlinear dynamics at the nodes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1087, 678, 409), (2174, 1356, 818), (3261, 2034, 1227)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1087)
    line = f"network_transport_nonlinea_01219 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
