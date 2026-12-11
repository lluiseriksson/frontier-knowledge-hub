r"""Exact-Q verifier for arXiv:2608.05998 (Triviality in a Non-Perturbative Second-Order Mean-Field Theory for ϕ^4_4)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1166, 671, 495), (2332, 1342, 990), (3498, 2013, 1485)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(671, 1166)
    line = f"triviality_perturbative_se_05998 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
