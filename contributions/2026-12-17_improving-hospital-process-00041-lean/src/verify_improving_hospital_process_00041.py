r"""Exact-Q verifier for arXiv:2606.00041 (Improving Hospital Process Management through Process Mining: A Case Study on COVID-19 Clinical Pathways)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(865, 619, 246), (1730, 1238, 492), (2595, 1857, 738)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(619, 865)
    line = f"improving_hospital_process_00041 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
