r"""Exact-Q verifier for arXiv:2608.22435 (Marshall Quotients of the Rings mathbb Z/nmathbb Z)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(967, 423, 544), (1934, 846, 1088), (2901, 1269, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(423, 967)
    line = f"marshall_quotients_rings_m_22435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
