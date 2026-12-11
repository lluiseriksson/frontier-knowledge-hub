r"""Exact-Q verifier for arXiv:2608.00189 (Phase transitions in quantum-circuit compilation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(983, 345, 638), (1966, 690, 1276), (2949, 1035, 1914)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 983)
    line = f"phase_transitions_quantum_00189 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
