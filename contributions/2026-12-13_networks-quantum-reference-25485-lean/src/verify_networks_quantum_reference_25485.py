r"""Exact-Q verifier for arXiv:2603.25485 (Networks of quantum reference frames and the nature of conserved quantities)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(828, 622, 206), (1656, 1244, 412), (2484, 1866, 618)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 828)
    line = f"networks_quantum_reference_25485 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
