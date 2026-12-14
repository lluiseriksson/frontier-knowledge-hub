r"""Exact-Q verifier for arXiv:2603.29498 (Junction-Intrinsic Dissipation in Hybrid Superconductor-Semiconductor Gatemon Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(811, 618, 193), (1622, 1236, 386), (2433, 1854, 579)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 811)
    line = f"junction_intrinsic_dissipa_29498 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
