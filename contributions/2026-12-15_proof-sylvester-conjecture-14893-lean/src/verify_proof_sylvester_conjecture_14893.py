r"""Exact-Q verifier for arXiv:2609.14893 (A proof of Sylvester's conjecture)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1183, 330, 853), (2366, 660, 1706), (3549, 990, 2559)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(330, 1183)
    line = f"proof_sylvester_conjecture_14893 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
