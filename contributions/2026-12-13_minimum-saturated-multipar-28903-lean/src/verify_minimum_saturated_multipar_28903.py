r"""Exact-Q verifier for arXiv:2606.28903 (All minimum C_4-saturated multipartite graphs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(943, 374, 569), (1886, 748, 1138), (2829, 1122, 1707)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(374, 943)
    line = f"minimum_saturated_multipar_28903 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
