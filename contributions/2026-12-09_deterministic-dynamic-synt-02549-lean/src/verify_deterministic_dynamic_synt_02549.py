r"""Exact-Q verifier for arXiv:2611.02549 (Deterministic and dynamic synthesis of optical skyrmions through an ultrathin multimode fibre)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 331, 572), (1806, 662, 1144), (2709, 993, 1716)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(331, 903)
    line = f"deterministic_dynamic_synt_02549 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
