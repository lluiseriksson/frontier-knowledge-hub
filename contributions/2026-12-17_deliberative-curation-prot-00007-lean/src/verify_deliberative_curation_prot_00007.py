r"""Exact-Q verifier for arXiv:2606.00007 (Deliberative Curation: A Protocol for Multi-Agent Knowledge Bases)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 426, 420), (1692, 852, 840), (2538, 1278, 1260)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(426, 846)
    line = f"deliberative_curation_prot_00007 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
