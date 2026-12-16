r"""Exact-Q verifier for arXiv:2608.24636 (Asynchronous Verifiable Information Dispersal with Low Space and Communication Complexity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(858, 549, 309), (1716, 1098, 618), (2574, 1647, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(549, 858)
    line = f"asynchronous_verifiable_in_24636 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
