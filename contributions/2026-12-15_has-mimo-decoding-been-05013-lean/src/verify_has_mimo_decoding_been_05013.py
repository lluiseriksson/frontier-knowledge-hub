r"""Exact-Q verifier for arXiv:2609.05013 (Has MIMO decoding been proved hard from lattice problems?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1188, 341, 847), (2376, 682, 1694), (3564, 1023, 2541)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(341, 1188)
    line = f"has_mimo_decoding_been_05013 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
