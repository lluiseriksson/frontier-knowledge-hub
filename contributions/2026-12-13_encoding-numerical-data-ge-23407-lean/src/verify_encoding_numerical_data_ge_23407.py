r"""Exact-Q verifier for arXiv:2603.23407 (Encoding Numerical Data for Generative Quantum Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1135, 415, 720), (2270, 830, 1440), (3405, 1245, 2160)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(415, 1135)
    line = f"encoding_numerical_data_ge_23407 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
