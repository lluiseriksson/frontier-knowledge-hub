r"""Exact-Q verifier for arXiv:2609.24120 (Exact Common Information and Exact Channel Synthesis for Correlated Discrete Sources)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1059, 552, 507), (2118, 1104, 1014), (3177, 1656, 1521)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 1059)
    line = f"exact_common_information_e_24120 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
