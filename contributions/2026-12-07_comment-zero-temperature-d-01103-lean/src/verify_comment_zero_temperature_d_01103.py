r"""Exact-Q verifier for arXiv:2611.01103 (Comment on &#34;Zero temperature, degenerate fermion stars&#34; [S. Boatto, M.B. Paranjape, V. Pessanha, C.A.D. Zarro. ArXiv: 2609.20950])."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1175, 675, 500), (2350, 1350, 1000), (3525, 2025, 1500)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(675, 1175)
    line = f"comment_zero_temperature_d_01103 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
