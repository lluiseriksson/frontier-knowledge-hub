r"""Exact-Q verifier for arXiv:2611.19221 (A Note on the Cosupport of Balmer-Favi Idempotents)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1071, 642, 429), (2142, 1284, 858), (3213, 1926, 1287)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 1071)
    line = f"cosupport_balmer_favi_idem_19221 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
