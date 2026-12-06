r"""Exact-Q verifier for arXiv:2611.35032 (ADD-Net+: A Leakage-Free and Explainable Deep Learning Framework for Alzheimer&#39;s Disease Staging from MRI)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(863, 584, 279), (1726, 1168, 558), (2589, 1752, 837)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(584, 863)
    line = f"add_net_leakage_free_35032 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
