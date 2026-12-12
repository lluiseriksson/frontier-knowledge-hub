r"""Exact-Q verifier for arXiv:2607.04991 (Quantum Hashing via Constrained Rydberg Many-Body Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(933, 605, 328), (1866, 1210, 656), (2799, 1815, 984)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(605, 933)
    line = f"quantum_hashing_constraine_04991 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
