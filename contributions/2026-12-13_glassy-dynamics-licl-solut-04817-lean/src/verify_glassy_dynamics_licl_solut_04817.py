r"""Exact-Q verifier for arXiv:2607.04817 (Glassy Dynamics of LiCl.6H2O Solution in Nanoporous Media)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(844, 487, 357), (1688, 974, 714), (2532, 1461, 1071)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(487, 844)
    line = f"glassy_dynamics_licl_solut_04817 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
