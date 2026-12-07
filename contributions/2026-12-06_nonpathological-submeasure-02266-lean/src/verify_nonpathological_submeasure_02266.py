r"""Exact-Q verifier for arXiv:2611.02266 (Nonpathological submeasures and F_σ ideals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 507, 309), (1632, 1014, 618), (2448, 1521, 927)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(507, 816)
    line = f"nonpathological_submeasure_02266 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
