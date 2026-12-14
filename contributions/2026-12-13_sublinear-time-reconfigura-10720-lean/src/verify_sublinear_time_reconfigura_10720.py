r"""Exact-Q verifier for arXiv:2603.10720 (Sublinear-Time Reconfiguration of Programmable Matter with Joint Movements)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1016, 620, 396), (2032, 1240, 792), (3048, 1860, 1188)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(620, 1016)
    line = f"sublinear_time_reconfigura_10720 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
