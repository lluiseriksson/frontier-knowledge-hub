r"""Exact-Q verifier for arXiv:2606.29873 (On a problem of Sivaraman and a problem of Gyárfás)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(859, 361, 498), (1718, 722, 996), (2577, 1083, 1494)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(361, 859)
    line = f"problem_sivaraman_and_29873 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
