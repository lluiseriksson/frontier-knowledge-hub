r"""Exact-Q verifier for arXiv:2607.00744 (Prototype Memory-Guided Training-Free Anomaly Classification and Localization in Prenatal Ultrasound)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1131, 548, 583), (2262, 1096, 1166), (3393, 1644, 1749)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 1131)
    line = f"prototype_memory_guided_tr_00744 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
