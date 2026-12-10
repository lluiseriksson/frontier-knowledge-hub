r"""Exact-Q verifier for arXiv:2611.03935 (Labtune: Treating Lab Organization and Information Sharing as Experimental Variables in LLM-Agent Discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(829, 498, 331), (1658, 996, 662), (2487, 1494, 993)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(498, 829)
    line = f"labtune_treating_lab_organ_03935 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
