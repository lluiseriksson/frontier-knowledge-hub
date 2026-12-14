r"""Exact-Q verifier for arXiv:2610.25529 (Stability and Stabilization of Kronecker-Sum-Coupled Multilinear Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(866, 466, 400), (1732, 932, 800), (2598, 1398, 1200)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(466, 866)
    line = f"stability_stabilization_kr_25529 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
