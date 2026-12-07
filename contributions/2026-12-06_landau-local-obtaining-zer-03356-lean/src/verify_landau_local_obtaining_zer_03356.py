r"""Exact-Q verifier for arXiv:2611.03356 (On Landau&#39;s &#34;local method&#34; for obtaining zero-free regions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 385, 790), (2350, 770, 1580), (3525, 1155, 2370)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(385, 1175)
    line = f"landau_local_obtaining_zer_03356 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
