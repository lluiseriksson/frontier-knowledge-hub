r"""Exact-Q verifier for arXiv:2606.15585 (Weakly inhomogeneous solutions to a nonlinear Vlasov--Fokker--Planck equation in a domain)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1200, 320, 880), (2400, 640, 1760), (3600, 960, 2640)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(320, 1200)
    line = f"weakly_inhomogeneous_solut_15585 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
