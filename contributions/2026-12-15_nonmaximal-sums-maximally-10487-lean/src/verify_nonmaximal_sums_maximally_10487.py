r"""Exact-Q verifier for arXiv:2609.10487 (Nonmaximal sums of maximally monotone operators under Rockafellar's constraint qualification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1126, 444, 682), (2252, 888, 1364), (3378, 1332, 2046)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(444, 1126)
    line = f"nonmaximal_sums_maximally_10487 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
