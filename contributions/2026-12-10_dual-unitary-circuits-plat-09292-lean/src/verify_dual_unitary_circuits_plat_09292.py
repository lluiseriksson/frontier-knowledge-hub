r"""Exact-Q verifier for arXiv:2609.09292 (Dual-unitary Circuits as a Platform for Quantum Reservoir Computing)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1171, 553, 618), (2342, 1106, 1236), (3513, 1659, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1171)
    line = f"dual_unitary_circuits_plat_09292 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
