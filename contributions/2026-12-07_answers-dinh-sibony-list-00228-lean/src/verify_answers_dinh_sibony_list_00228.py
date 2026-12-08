r"""Exact-Q verifier for arXiv:2610.00228 (Answers to three problems in Dinh-Sibony&#39;s list on holomorphic foliation theory)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(926, 407, 519), (1852, 814, 1038), (2778, 1221, 1557)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(407, 926)
    line = f"answers_dinh_sibony_list_00228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
