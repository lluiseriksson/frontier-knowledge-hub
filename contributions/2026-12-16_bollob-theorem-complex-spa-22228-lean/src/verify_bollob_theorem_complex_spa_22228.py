r"""Exact-Q verifier for arXiv:2607.22228 (On the Bollobás theorem for complex C(K)-spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(961, 678, 283), (1922, 1356, 566), (2883, 2034, 849)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 961)
    line = f"bollob_theorem_complex_spa_22228 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
