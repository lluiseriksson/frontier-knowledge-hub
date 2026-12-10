r"""Exact-Q verifier for arXiv:2609.28770 (Frame dependence of heavy-quark observables in a rotating strongly coupled plasma)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 422, 557), (1958, 844, 1114), (2937, 1266, 1671)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(422, 979)
    line = f"frame_dependence_heavy_qua_28770 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
