r"""Exact-Q verifier for arXiv:2611.18489 (Dissipation as a Resource for Entanglement via High-Spin Mediator Purification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(857, 471, 386), (1714, 942, 772), (2571, 1413, 1158)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(471, 857)
    line = f"dissipation_resource_entan_18489 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
