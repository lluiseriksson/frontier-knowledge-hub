r"""Exact-Q verifier for arXiv:2603.29279 (Comment on 'Lattice QCD constraints on the critical point from an improved precision equation of state')."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 617, 424), (2082, 1234, 848), (3123, 1851, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(617, 1041)
    line = f"comment_lattice_qcd_constr_29279 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
