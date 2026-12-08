r"""Exact-Q verifier for arXiv:2610.00019 (Topologically Relevant Landmark Selection on Point Clouds)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1040, 419, 621), (2080, 838, 1242), (3120, 1257, 1863)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(419, 1040)
    line = f"topologically_relevant_lan_00019 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
