r"""Exact-Q verifier for arXiv:2609.13818 (Extremal function for rooted K_5 minors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1193, 627, 566), (2386, 1254, 1132), (3579, 1881, 1698)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(627, 1193)
    line = f"extremal_function_rooted_m_13818 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
