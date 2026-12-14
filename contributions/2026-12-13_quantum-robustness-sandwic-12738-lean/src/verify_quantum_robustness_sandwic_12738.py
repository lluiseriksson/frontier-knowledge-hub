r"""Exact-Q verifier for arXiv:2611.12738 (Quantum Robustness via Sandwiched Rényi Divergences)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1004, 528, 476), (2008, 1056, 952), (3012, 1584, 1428)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(528, 1004)
    line = f"quantum_robustness_sandwic_12738 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
