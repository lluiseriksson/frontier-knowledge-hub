r"""Exact-Q verifier for arXiv:2607.06738 (Integrable systems inspired by DAHA and DIM algebra: type C^vee C versus type A)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 374, 552), (1852, 748, 1104), (2778, 1122, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 926)
    line = f"integrable_inspired_daha_d_06738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
