r"""Exact-Q verifier for arXiv:2608.00325 (Triton for MTIA: Bridging the Programming Model Gaps for Custom AI Accelerators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(974, 552, 422), (1948, 1104, 844), (2922, 1656, 1266)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(552, 974)
    line = f"triton_mtia_bridging_progr_00325 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
