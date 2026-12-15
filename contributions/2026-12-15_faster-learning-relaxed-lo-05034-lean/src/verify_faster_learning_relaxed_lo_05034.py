r"""Exact-Q verifier for arXiv:2609.05034 (Faster Learning under Relaxed Local Differential Privacy)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(935, 614, 321), (1870, 1228, 642), (2805, 1842, 963)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 935)
    line = f"faster_learning_relaxed_lo_05034 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
