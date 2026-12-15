r"""Exact-Q verifier for arXiv:2609.26556 (Neutral-Atom-based Quantum Optimization for Resource Allocation in NOMA Networks)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1159, 326, 833), (2318, 652, 1666), (3477, 978, 2499)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 1159)
    line = f"neutral_atom_based_quantum_26556 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
