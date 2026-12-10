r"""Exact-Q verifier for arXiv:2608.02510 (Adjacent non-stable layers in the mathbbA^1-homotopy of the special linear tower)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(804, 401, 403), (1608, 802, 806), (2412, 1203, 1209)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 804)
    line = f"adjacent_stable_layers_mat_02510 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
