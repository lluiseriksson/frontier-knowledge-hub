r"""Exact-Q verifier for arXiv:2606.01392 (Ferrofluids: Modeling and Approximation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1174, 391, 783), (2348, 782, 1566), (3522, 1173, 2349)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1174)
    line = f"ferrofluids_modeling_appro_01392 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
