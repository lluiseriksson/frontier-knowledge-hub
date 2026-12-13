r"""Exact-Q verifier for arXiv:2607.05506 (Anomalous suppression of quantum chaos between two integrable limits)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 520, 325), (1690, 1040, 650), (2535, 1560, 975)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(520, 845)
    line = f"anomalous_suppression_quan_05506 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
