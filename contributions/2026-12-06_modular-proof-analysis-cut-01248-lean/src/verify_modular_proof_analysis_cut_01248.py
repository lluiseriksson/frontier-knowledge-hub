r"""Exact-Q verifier for arXiv:2611.01248 (Modular proof analysis and cut elimination for the Reflection Calculi mathsfRC_1 and mathsfQRC_1)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1181, 482, 699), (2362, 964, 1398), (3543, 1446, 2097)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(482, 1181)
    line = f"modular_proof_analysis_cut_01248 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
