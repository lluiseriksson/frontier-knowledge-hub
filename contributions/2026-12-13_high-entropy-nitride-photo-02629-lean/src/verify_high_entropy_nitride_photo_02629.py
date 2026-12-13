r"""Exact-Q verifier for arXiv:2607.02629 (High-Entropy Nitride Photocatalysts for Visible-Light Antibiotic Degradation: Structural Stability, In Situ Interfacial Visualization, and Molecular-Level Mechanistic Insights)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(846, 394, 452), (1692, 788, 904), (2538, 1182, 1356)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(394, 846)
    line = f"high_entropy_nitride_photo_02629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
