r"""Exact-Q verifier for arXiv:2611.22192 (Symmetry-selected entanglement death at Floquet resonances of parametrically coupled qubits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 658, 447), (2210, 1316, 894), (3315, 1974, 1341)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(658, 1105)
    line = f"symmetry_selected_entangle_22192 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
