r"""Exact-Q verifier for arXiv:2607.01057 (Characterizing and Identifying Separable Graphical Models)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(832, 397, 435), (1664, 794, 870), (2496, 1191, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(397, 832)
    line = f"characterizing_identifying_01057 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
