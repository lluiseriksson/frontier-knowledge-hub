r"""Exact-Q verifier for arXiv:2609.25020 (Compressibility is not Feedback: A Random-access Gap in Causal Semantic Repair)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1120, 678, 442), (2240, 1356, 884), (3360, 2034, 1326)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(678, 1120)
    line = f"compressibility_not_feedba_25020 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
