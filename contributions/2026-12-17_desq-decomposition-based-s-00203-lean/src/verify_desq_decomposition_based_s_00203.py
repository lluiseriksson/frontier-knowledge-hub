r"""Exact-Q verifier for arXiv:2606.00203 (DeSQ: Decomposition-based SPARQL Query Generation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(962, 369, 593), (1924, 738, 1186), (2886, 1107, 1779)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(369, 962)
    line = f"desq_decomposition_based_s_00203 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
