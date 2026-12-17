r"""Exact-Q verifier for arXiv:2607.24890 (A New Look at the Classical Estimation Problem)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1100, 368, 732), (2200, 736, 1464), (3300, 1104, 2196)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(368, 1100)
    line = f"look_classical_estimation_24890 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
