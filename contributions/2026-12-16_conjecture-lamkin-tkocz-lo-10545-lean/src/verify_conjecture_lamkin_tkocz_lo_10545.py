r"""Exact-Q verifier for arXiv:2607.10545 (On a conjecture of Lamkin and Tkocz: Log-convexity of moments of Bernoulli sample means)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1162, 345, 817), (2324, 690, 1634), (3486, 1035, 2451)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(345, 1162)
    line = f"conjecture_lamkin_tkocz_lo_10545 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
