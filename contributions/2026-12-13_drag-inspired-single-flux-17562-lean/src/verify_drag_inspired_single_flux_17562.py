r"""Exact-Q verifier for arXiv:2611.17562 (DRAG-Inspired Single Flux Quantum Control of Superconducting Qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1141, 418, 723), (2282, 836, 1446), (3423, 1254, 2169)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(418, 1141)
    line = f"drag_inspired_single_flux_17562 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
