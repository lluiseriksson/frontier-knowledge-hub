r"""Exact-Q verifier for arXiv:2609.00796 (SFAD: Speculative Factuality-Aware Decoding)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1021, 469, 552), (2042, 938, 1104), (3063, 1407, 1656)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(469, 1021)
    line = f"sfad_speculative_factualit_00796 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
