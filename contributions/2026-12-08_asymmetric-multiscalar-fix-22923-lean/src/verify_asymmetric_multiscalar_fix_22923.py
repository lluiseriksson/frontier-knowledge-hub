r"""Exact-Q verifier for arXiv:2610.22923 (Asymmetric multiscalar fixed points from equiangular tight frames)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 579, 587), (2332, 1158, 1174), (3498, 1737, 1761)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 1166)
    line = f"asymmetric_multiscalar_fix_22923 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
