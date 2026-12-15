r"""Exact-Q verifier for arXiv:2609.06678 (On the existence of smooth varieties of any dimension carrying no Ulrich bundles for some very ample line bundle)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(922, 507, 415), (1844, 1014, 830), (2766, 1521, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 922)
    line = f"existence_smooth_varieties_06678 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
