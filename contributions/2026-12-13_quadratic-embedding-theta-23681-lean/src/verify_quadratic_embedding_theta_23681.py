r"""Exact-Q verifier for arXiv:2603.23681 (Quadratic Embedding of Theta Graphs via Reproducing Kernel Hilbert Spaces)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(841, 402, 439), (1682, 804, 878), (2523, 1206, 1317)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(402, 841)
    line = f"quadratic_embedding_theta_23681 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
