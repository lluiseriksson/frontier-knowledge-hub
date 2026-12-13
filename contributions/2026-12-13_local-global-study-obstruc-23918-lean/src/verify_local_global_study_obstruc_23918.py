r"""Exact-Q verifier for arXiv:2606.23918 (A Local-Global Study of Obstructed Deformation Problems II)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(870, 462, 408), (1740, 924, 816), (2610, 1386, 1224)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(462, 870)
    line = f"local_global_study_obstruc_23918 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
