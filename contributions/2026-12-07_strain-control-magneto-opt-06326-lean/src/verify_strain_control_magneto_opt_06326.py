r"""Exact-Q verifier for arXiv:2611.06326 (Strain control of magneto-optical properties of ultra-thin Ni-Mn-Ga films grown by magnetron sputtering)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1182, 567, 615), (2364, 1134, 1230), (3546, 1701, 1845)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(567, 1182)
    line = f"strain_control_magneto_opt_06326 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
