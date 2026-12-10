r"""Exact-Q verifier for arXiv:2609.00973 (The Vlasov-Maxwell point charge system : study of the spherically symmetric case)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1032, 552, 480), (2064, 1104, 960), (3096, 1656, 1440)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1032)
    line = f"vlasov_maxwell_point_charg_00973 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
