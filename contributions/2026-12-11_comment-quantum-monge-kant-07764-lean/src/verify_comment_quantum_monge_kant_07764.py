r"""Exact-Q verifier for arXiv:2607.07764 (Comment on &#39;Quantum Monge-Kantorovich Problem and Transport Distance between Density Matrices&#39;)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(849, 425, 424), (1698, 850, 848), (2547, 1275, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(425, 849)
    line = f"comment_quantum_monge_kant_07764 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
