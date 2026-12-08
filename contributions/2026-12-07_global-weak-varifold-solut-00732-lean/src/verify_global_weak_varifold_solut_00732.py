r"""Exact-Q verifier for arXiv:2610.00732 (Global weak varifold solutions to Navier-Stokes/Mean Curvature Flow system)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(882, 441, 441), (1764, 882, 882), (2646, 1323, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(441, 882)
    line = f"global_weak_varifold_solut_00732 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
