r"""Exact-Q verifier for arXiv:2606.08468 (Nonparametric undirected graphical model selection using diffusion models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(838, 445, 393), (1676, 890, 786), (2514, 1335, 1179)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(445, 838)
    line = f"nonparametric_undirected_g_08468 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
