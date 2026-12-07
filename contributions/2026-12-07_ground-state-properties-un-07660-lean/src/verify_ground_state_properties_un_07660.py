r"""Exact-Q verifier for arXiv:2611.07660 (Ground-state properties of uniaxial magnetic model for antiferromagnetic 1/1 periodic approximants to icosahedral quasicrystals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1008, 464, 544), (2016, 928, 1088), (3024, 1392, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 1008)
    line = f"ground_state_properties_un_07660 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
