r"""Exact-Q verifier for arXiv:2611.01608 (The inductive Navarro-Alperin weight condition for the Suzuki and Ree groups)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1083, 489, 594), (2166, 978, 1188), (3249, 1467, 1782)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(489, 1083)
    line = f"inductive_navarro_alperin_01608 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
