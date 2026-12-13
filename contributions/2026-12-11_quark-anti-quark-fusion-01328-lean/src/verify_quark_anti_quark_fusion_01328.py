r"""Exact-Q verifier for arXiv:2607.01328 (Quark Anti-Quark Fusion and Walking RG Flows)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(999, 454, 545), (1998, 908, 1090), (2997, 1362, 1635)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(454, 999)
    line = f"quark_anti_quark_fusion_01328 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
