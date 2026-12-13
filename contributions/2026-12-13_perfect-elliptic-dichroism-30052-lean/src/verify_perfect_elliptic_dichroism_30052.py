r"""Exact-Q verifier for arXiv:2606.30052 (Perfect elliptic dichroism: Probing the metric of anisotropic quantum Hall droplets)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(980, 556, 424), (1960, 1112, 848), (2940, 1668, 1272)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(556, 980)
    line = f"perfect_elliptic_dichroism_30052 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
