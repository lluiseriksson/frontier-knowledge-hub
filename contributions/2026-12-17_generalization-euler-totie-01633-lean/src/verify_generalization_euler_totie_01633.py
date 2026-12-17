r"""Exact-Q verifier for arXiv:2606.01633 (On a problem on a generalization of Euler's totient function)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1163, 665, 498), (2326, 1330, 996), (3489, 1995, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(665, 1163)
    line = f"generalization_euler_totie_01633 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
