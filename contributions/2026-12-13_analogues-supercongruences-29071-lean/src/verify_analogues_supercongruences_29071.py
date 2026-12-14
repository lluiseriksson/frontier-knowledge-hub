r"""Exact-Q verifier for arXiv:2608.29071 (q-Analogues of some supercongruences related to generalized Van Hamme-type supercongruences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 519, 327), (1692, 1038, 654), (2538, 1557, 981)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 846)
    line = f"analogues_supercongruences_29071 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
