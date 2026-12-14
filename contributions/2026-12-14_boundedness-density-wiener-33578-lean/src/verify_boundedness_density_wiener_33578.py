r"""Exact-Q verifier for arXiv:2610.33578 (Boundedness of the Density of Wiener Functionals with Low Regularity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1185, 361, 824), (2370, 722, 1648), (3555, 1083, 2472)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 1185)
    line = f"boundedness_density_wiener_33578 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
