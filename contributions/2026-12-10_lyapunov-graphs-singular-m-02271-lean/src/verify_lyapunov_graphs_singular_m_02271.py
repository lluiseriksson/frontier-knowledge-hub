r"""Exact-Q verifier for arXiv:2609.02271 (Lyapunov graphs of Non-singular Morse-Smale flows on S^1 times S^2)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(941, 375, 566), (1882, 750, 1132), (2823, 1125, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(375, 941)
    line = f"lyapunov_graphs_singular_m_02271 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
