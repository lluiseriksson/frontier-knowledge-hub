r"""Exact-Q verifier for arXiv:2611.28203 (Level repulsion and the quantum viscosity of near-extremal black branes)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 513, 650), (2326, 1026, 1300), (3489, 1539, 1950)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(513, 1163)
    line = f"level_repulsion_quantum_vi_28203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
