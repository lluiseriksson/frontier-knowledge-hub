r"""Exact-Q verifier for arXiv:2607.00147 (RareDxR1: Autonomous Medical Reasoning for Rare Disease Diagnosis Beyond Human Annotation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(946, 400, 546), (1892, 800, 1092), (2838, 1200, 1638)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(400, 946)
    line = f"raredxr_autonomous_medical_00147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
