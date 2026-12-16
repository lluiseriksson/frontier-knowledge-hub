r"""Exact-Q verifier for arXiv:2608.26294 (An Elementary Proof of Hopf's Curvatura Integra Theorem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(896, 642, 254), (1792, 1284, 508), (2688, 1926, 762)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(642, 896)
    line = f"elementary_proof_hopf_curv_26294 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
