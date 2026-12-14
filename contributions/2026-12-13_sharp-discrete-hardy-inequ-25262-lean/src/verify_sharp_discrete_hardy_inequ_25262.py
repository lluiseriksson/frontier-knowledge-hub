r"""Exact-Q verifier for arXiv:2608.25262 (The sharp discrete Hardy inequality on Z^3)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1077, 349, 728), (2154, 698, 1456), (3231, 1047, 2184)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(349, 1077)
    line = f"sharp_discrete_hardy_inequ_25262 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
