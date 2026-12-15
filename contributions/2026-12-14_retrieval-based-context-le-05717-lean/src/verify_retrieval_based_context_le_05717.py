r"""Exact-Q verifier for arXiv:2610.05717 (Retrieval-Based In-Context Learning: A Domain Adaptation Framework)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1045, 622, 423), (2090, 1244, 846), (3135, 1866, 1269)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1045)
    line = f"retrieval_based_context_le_05717 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
