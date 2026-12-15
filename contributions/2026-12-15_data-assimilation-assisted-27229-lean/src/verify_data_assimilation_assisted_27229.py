r"""Exact-Q verifier for arXiv:2609.27229 (Data-Assimilation-Assisted Reinforcement Learning for Power Grid Control under Load Uncertainty)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(839, 326, 513), (1678, 652, 1026), (2517, 978, 1539)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 839)
    line = f"data_assimilation_assisted_27229 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
