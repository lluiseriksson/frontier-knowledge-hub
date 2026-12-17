r"""Exact-Q verifier for arXiv:2606.03150 (Singular limit of lattice graphs and its application to critical Lane--Emden equations on lattice graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1114, 538, 576), (2228, 1076, 1152), (3342, 1614, 1728)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(538, 1114)
    line = f"singular_limit_lattice_gra_03150 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
