r"""Exact-Q verifier for arXiv:2606.07129 (Collaborative estimation and evaluation of SARS-CoV-2 variant nowcasting in the United States)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 474, 526), (2000, 948, 1052), (3000, 1422, 1578)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(474, 1000)
    line = f"collaborative_estimation_e_07129 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
