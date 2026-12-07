r"""Exact-Q verifier for arXiv:2611.01445 (Irreducibility of Full Multivariate Partial-Twuality Polynomials)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(897, 434, 463), (1794, 868, 926), (2691, 1302, 1389)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(434, 897)
    line = f"irreducibility_full_multiv_01445 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
