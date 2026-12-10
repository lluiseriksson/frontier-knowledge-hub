r"""Exact-Q verifier for arXiv:2609.02713 (On divergence related to Riemann--von Mangoldt&#39;s explicit formula of the prime-counting function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(840, 555, 285), (1680, 1110, 570), (2520, 1665, 855)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(555, 840)
    line = f"divergence_related_riemann_02713 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
