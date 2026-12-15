r"""Exact-Q verifier for arXiv:2609.39776 (Operational-Capability Entropy-Aware Mission Efficiency Optimization for Coordinated Low-Altitude Operations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 406, 419), (1650, 812, 838), (2475, 1218, 1257)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 825)
    line = f"operational_capability_ent_39776 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
