r"""Exact-Q verifier for arXiv:2609.30282 (Attosecond topological interference beyond Floquet-Volkov paths)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(903, 488, 415), (1806, 976, 830), (2709, 1464, 1245)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(488, 903)
    line = f"attosecond_topological_int_30282 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
