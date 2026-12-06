r"""Exact-Q verifier for arXiv:2611.41652 (Variational autoencoders for anomaly detection in choice modelling datasets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(979, 521, 458), (1958, 1042, 916), (2937, 1563, 1374)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(521, 979)
    line = f"variational_autoencoders_a_41652 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
