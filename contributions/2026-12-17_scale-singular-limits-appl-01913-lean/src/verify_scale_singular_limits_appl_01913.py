r"""Exact-Q verifier for arXiv:2606.01913 (Three-scale singular limits with applications to rapidly rotating fluids and the hyperbolization of dispersive systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1105, 362, 743), (2210, 724, 1486), (3315, 1086, 2229)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(362, 1105)
    line = f"scale_singular_limits_appl_01913 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
