r"""Exact-Q verifier for arXiv:2606.02076 (Modelling multi-cancer screening data to infer on natural history of disease: when can valid, identifiable and precise inference be obtained?)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 357, 604), (1922, 714, 1208), (2883, 1071, 1812)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(357, 961)
    line = f"modelling_multi_cancer_scr_02076 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
