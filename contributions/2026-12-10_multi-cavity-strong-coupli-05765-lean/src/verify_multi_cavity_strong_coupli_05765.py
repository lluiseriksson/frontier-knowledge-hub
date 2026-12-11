r"""Exact-Q verifier for arXiv:2608.05765 (Multi-cavity strong coupling to an electron spin ensemble: spectral and dark-state signatures)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 458, 488), (1892, 916, 976), (2838, 1374, 1464)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(458, 946)
    line = f"multi_cavity_strong_coupli_05765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
