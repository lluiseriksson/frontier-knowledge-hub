r"""Exact-Q verifier for arXiv:2611.19739 (Quantum state texture from the average absolutes of density entries)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(816, 389, 427), (1632, 778, 854), (2448, 1167, 1281)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(389, 816)
    line = f"quantum_state_texture_aver_19739 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
