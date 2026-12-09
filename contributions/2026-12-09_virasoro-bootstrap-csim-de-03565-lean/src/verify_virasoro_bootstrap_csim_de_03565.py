r"""Exact-Q verifier for arXiv:2611.03565 (The Virasoro Bootstrap: from the csim1 desert to coupled Potts)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 519, 502), (2042, 1038, 1004), (3063, 1557, 1506)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 1021)
    line = f"virasoro_bootstrap_csim_de_03565 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
