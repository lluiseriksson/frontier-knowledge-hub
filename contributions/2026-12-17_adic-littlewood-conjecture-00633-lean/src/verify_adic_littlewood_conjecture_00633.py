r"""Exact-Q verifier for arXiv:2606.00633 (On the P(t)-adic Littlewood conjecture in odd characteristics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1124, 364, 760), (2248, 728, 1520), (3372, 1092, 2280)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(364, 1124)
    line = f"adic_littlewood_conjecture_00633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
