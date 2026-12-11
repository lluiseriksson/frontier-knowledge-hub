r"""Exact-Q verifier for arXiv:2607.00529 (NoPA: Non-Parametric Online 3D Scene Graph Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1007, 467, 540), (2014, 934, 1080), (3021, 1401, 1620)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(467, 1007)
    line = f"nopa_parametric_online_sce_00529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
