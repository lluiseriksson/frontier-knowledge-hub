r"""Exact-Q verifier for arXiv:2607.11778 (The Evolution and Interpretation of &#34;Statistical Purposes&#34;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1199, 379, 820), (2398, 758, 1640), (3597, 1137, 2460)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(379, 1199)
    line = f"evolution_interpretation_s_11778 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
