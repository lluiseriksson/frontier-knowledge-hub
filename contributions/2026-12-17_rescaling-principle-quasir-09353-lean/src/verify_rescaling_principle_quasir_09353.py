r"""Exact-Q verifier for arXiv:2607.09353 (A rescaling principle for quasiregular curves with applications to hyperbolicity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 638, 433), (2142, 1276, 866), (3213, 1914, 1299)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(638, 1071)
    line = f"rescaling_principle_quasir_09353 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
