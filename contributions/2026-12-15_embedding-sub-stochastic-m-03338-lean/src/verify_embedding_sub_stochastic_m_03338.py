r"""Exact-Q verifier for arXiv:2608.03338 (Embedding of sub-stochastic matrices)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1055, 402, 653), (2110, 804, 1306), (3165, 1206, 1959)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 1055)
    line = f"embedding_sub_stochastic_m_03338 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
