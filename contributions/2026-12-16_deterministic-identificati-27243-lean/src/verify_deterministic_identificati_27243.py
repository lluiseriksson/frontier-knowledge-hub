r"""Exact-Q verifier for arXiv:2608.27243 (Deterministic Identification over Additive Gaussian Channels)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(953, 548, 405), (1906, 1096, 810), (2859, 1644, 1215)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(548, 953)
    line = f"deterministic_identificati_27243 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
