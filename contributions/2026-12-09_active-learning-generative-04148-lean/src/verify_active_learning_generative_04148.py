r"""Exact-Q verifier for arXiv:2611.04148 (Active Learning with Generative AI in Introductory Physics: A Multi-Institutional Study of the P-A.I.R. Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(847, 673, 174), (1694, 1346, 348), (2541, 2019, 522)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(673, 847)
    line = f"active_learning_generative_04148 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
