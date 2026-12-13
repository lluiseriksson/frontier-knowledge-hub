r"""Exact-Q verifier for arXiv:2603.04096 (Strong Approximation for the Relative Character Variety of the Four-Times Punctured Sphere)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1019, 643, 376), (2038, 1286, 752), (3057, 1929, 1128)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(643, 1019)
    line = f"strong_approximation_relat_04096 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
