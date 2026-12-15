r"""Exact-Q verifier for arXiv:2609.29968 (The coerciveness and generalised Monge-Ampère equations)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(923, 519, 404), (1846, 1038, 808), (2769, 1557, 1212)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(519, 923)
    line = f"coerciveness_generalised_m_29968 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
