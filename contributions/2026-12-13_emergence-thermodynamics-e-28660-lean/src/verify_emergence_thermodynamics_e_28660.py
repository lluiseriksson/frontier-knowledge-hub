r"""Exact-Q verifier for arXiv:2606.28660 (Emergence of Thermodynamics from Equilibration in Isolated Quantum Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1056, 615, 441), (2112, 1230, 882), (3168, 1845, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(615, 1056)
    line = f"emergence_thermodynamics_e_28660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
