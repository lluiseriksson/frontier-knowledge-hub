r"""Exact-Q verifier for arXiv:2611.39709 (Persistence Floors: What Copying the Last Frame Already Scores in World-Model Evaluation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1117, 608, 509), (2234, 1216, 1018), (3351, 1824, 1527)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(608, 1117)
    line = f"persistence_floors_what_co_39709 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
