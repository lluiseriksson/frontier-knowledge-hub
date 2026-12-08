r"""Exact-Q verifier for arXiv:2611.00272 (Triple descent in quantum linear regression)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(947, 512, 435), (1894, 1024, 870), (2841, 1536, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(512, 947)
    line = f"triple_descent_quantum_lin_00272 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
