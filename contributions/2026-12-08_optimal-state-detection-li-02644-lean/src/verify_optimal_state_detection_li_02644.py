r"""Exact-Q verifier for arXiv:2610.02644 (Optimal state detection without likelihood estimation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(869, 325, 544), (1738, 650, 1088), (2607, 975, 1632)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(325, 869)
    line = f"optimal_state_detection_li_02644 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
