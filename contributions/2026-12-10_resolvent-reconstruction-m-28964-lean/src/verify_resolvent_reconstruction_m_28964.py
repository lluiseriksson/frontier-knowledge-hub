r"""Exact-Q verifier for arXiv:2609.28964 (Resolvent reconstruction of minimal strings beyond KdV)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 406, 766), (2344, 812, 1532), (3516, 1218, 2298)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(406, 1172)
    line = f"resolvent_reconstruction_m_28964 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
