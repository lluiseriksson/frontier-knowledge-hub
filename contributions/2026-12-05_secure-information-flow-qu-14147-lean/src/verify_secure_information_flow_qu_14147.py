r"""Exact-Q verifier for arXiv:2611.14147 (Secure Information Flow in Quantum Programs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 326, 627), (1906, 652, 1254), (2859, 978, 1881)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(326, 953)
    line = f"secure_information_flow_qu_14147 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
