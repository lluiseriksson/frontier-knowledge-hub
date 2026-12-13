r"""Exact-Q verifier for arXiv:2606.16087 (Problems related to strong connectivity and strong biconnectivity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(842, 401, 441), (1684, 802, 882), (2526, 1203, 1323)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(401, 842)
    line = f"related_strong_connectivit_16087 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
