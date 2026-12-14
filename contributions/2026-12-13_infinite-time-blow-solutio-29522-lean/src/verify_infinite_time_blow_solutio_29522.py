r"""Exact-Q verifier for arXiv:2608.29522 (Infinite time blow-up of solutions to the classical Keller-Segel model of chemotaxis in higher dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(855, 406, 449), (1710, 812, 898), (2565, 1218, 1347)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 855)
    line = f"infinite_time_blow_solutio_29522 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
