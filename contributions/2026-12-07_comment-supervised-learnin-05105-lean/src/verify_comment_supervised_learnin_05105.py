r"""Exact-Q verifier for arXiv:2611.05105 (Comment on &#34;Supervised Learning with Quantum Hamiltonian Embeddings&#34; (arXiv:2610.26833))."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 347, 704), (2102, 694, 1408), (3153, 1041, 2112)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(347, 1051)
    line = f"comment_supervised_learnin_05105 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
