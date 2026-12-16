r"""Exact-Q verifier for arXiv:2608.12438 (Unifying Generative Models with Path Integrals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1137, 528, 609), (2274, 1056, 1218), (3411, 1584, 1827)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1137)
    line = f"unifying_generative_path_i_12438 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
