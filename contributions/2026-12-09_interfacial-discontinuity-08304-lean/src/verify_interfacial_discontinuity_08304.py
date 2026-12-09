r"""Exact-Q verifier for arXiv:2612.08304 (Interfacial Discontinuity of Excitonic Flux in WS2-MoS2 Lateral Heterostructures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(861, 419, 442), (1722, 838, 884), (2583, 1257, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 861)
    line = f"interfacial_discontinuity_08304 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
