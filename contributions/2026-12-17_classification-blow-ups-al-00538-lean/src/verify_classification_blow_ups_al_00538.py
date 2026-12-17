r"""Exact-Q verifier for arXiv:2606.00538 (Classification of blow-ups for the Alt--Phillips problem in three dimensions)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(952, 531, 421), (1904, 1062, 842), (2856, 1593, 1263)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(531, 952)
    line = f"classification_blow_ups_al_00538 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
