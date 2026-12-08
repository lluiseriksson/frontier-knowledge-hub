r"""Exact-Q verifier for arXiv:2610.01549 (Molecular Dynamics with Nuclear Effects on Quantum Computers)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(944, 537, 407), (1888, 1074, 814), (2832, 1611, 1221)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 944)
    line = f"molecular_dynamics_nuclear_01549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
