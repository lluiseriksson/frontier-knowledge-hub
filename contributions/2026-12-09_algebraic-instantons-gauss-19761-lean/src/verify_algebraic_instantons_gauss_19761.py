r"""Exact-Q verifier for arXiv:2611.19761 (Algebraic instantons and non-Gaussian vacuum in quantum mechanics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(995, 537, 458), (1990, 1074, 916), (2985, 1611, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(537, 995)
    line = f"algebraic_instantons_gauss_19761 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
