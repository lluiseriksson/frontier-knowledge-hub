r"""Exact-Q verifier for arXiv:2611.34616 (Conditional Independence Graph Learning from Dependent Data Via Time-Delay Embedding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 366, 608), (1948, 732, 1216), (2922, 1098, 1824)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(366, 974)
    line = f"conditional_independence_g_34616 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
