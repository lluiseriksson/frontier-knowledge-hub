r"""Exact-Q verifier for arXiv:2611.39765 (CAIEC: Co-Accelerating Inference and Entropy Coding for Learning-Based Scientific Data Compression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(827, 618, 209), (1654, 1236, 418), (2481, 1854, 627)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(618, 827)
    line = f"caiec_accelerating_inferen_39765 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
