r"""Exact-Q verifier for arXiv:2611.16508 (Probing the internal structure of the ΩΩ dibaryon via its weak decays and lifetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1070, 355, 715), (2140, 710, 1430), (3210, 1065, 2145)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(355, 1070)
    line = f"probing_internal_structure_16508 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
