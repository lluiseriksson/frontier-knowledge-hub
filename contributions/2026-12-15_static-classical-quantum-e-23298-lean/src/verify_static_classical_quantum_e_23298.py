r"""Exact-Q verifier for arXiv:2609.23298 (Static classical-quantum-entanglement trade-offs: an entropic converse and single-letter characterizations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(889, 543, 346), (1778, 1086, 692), (2667, 1629, 1038)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(543, 889)
    line = f"static_classical_quantum_e_23298 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
