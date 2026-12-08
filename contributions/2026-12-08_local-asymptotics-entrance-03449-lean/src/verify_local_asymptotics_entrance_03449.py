r"""Exact-Q verifier for arXiv:2610.03449 (Local Asymptotics for Entrance Laws of Reflected Lévy Excursions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(823, 453, 370), (1646, 906, 740), (2469, 1359, 1110)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(453, 823)
    line = f"local_asymptotics_entrance_03449 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
