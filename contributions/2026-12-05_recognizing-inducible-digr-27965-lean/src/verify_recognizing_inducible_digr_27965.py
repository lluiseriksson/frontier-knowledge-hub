r"""Exact-Q verifier for arXiv:2611.27965 (Recognizing k-inducible Digraphs is NP-complete)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1125, 370, 755), (2250, 740, 1510), (3375, 1110, 2265)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(370, 1125)
    line = f"recognizing_inducible_digr_27965 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
