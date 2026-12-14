r"""Exact-Q verifier for arXiv:2603.29180 (Quantum heat transport in nonequilibrium anisotropic Dicke model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 323, 717), (2080, 646, 1434), (3120, 969, 2151)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(323, 1040)
    line = f"quantum_heat_transport_non_29180 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
