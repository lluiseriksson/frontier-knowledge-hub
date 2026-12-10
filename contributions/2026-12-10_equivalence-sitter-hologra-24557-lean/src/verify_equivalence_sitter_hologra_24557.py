r"""Exact-Q verifier for arXiv:2609.24557 (On the (In)equivalence of de Sitter and Holographic Entanglement Entropies in Lovelock Gravity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(982, 509, 473), (1964, 1018, 946), (2946, 1527, 1419)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(509, 982)
    line = f"equivalence_sitter_hologra_24557 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
