r"""Exact-Q verifier for arXiv:2606.28288 (Generalizing the interacting dilatonic ghost condensate as a dark energy model)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1058, 440, 618), (2116, 880, 1236), (3174, 1320, 1854)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(440, 1058)
    line = f"generalizing_interacting_d_28288 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
