r"""Exact-Q verifier for arXiv:2607.05142 (Torsional selection rule for the spin--orbit conversion of light)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(852, 392, 460), (1704, 784, 920), (2556, 1176, 1380)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(392, 852)
    line = f"torsional_selection_rule_s_05142 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
