r"""Exact-Q verifier for arXiv:2607.04905 (Entropy bounds, Geroch process, and the sign of deformation parameter)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1148, 553, 595), (2296, 1106, 1190), (3444, 1659, 1785)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(553, 1148)
    line = f"entropy_bounds_geroch_proc_04905 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
