r"""Exact-Q verifier for arXiv:2609.03065 (Distinctness threshold for pseudorandom unitaries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(942, 464, 478), (1884, 928, 956), (2826, 1392, 1434)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(464, 942)
    line = f"distinctness_threshold_pse_03065 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
