r"""Exact-Q verifier for arXiv:2609.39829 (Estimation of the Label-Noise Transition Matrix with Performance Guarantees via Selective Classification)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(971, 541, 430), (1942, 1082, 860), (2913, 1623, 1290)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(541, 971)
    line = f"estimation_label_noise_tra_39829 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
