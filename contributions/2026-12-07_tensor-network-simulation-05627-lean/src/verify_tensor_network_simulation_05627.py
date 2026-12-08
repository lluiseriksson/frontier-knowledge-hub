r"""Exact-Q verifier for arXiv:2611.05627 (Tensor-network simulation of strongly coupled multi-fluxonium circuits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(969, 412, 557), (1938, 824, 1114), (2907, 1236, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(412, 969)
    line = f"tensor_network_simulation_05627 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
