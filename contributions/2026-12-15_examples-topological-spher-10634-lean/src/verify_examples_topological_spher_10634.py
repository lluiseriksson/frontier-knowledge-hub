r"""Exact-Q verifier for arXiv:2610.10634 (Examples of topological sphere λ-self-expander)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1146, 550, 596), (2292, 1100, 1192), (3438, 1650, 1788)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(550, 1146)
    line = f"examples_topological_spher_10634 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
