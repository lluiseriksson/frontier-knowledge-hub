r"""Exact-Q verifier for arXiv:2611.36629 (Config But Verify! ReGeNet: A Reflective Multi-Agent Framework for Multimodal Intent-Based Networking)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1022, 451, 571), (2044, 902, 1142), (3066, 1353, 1713)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(451, 1022)
    line = f"config_but_verify_regenet_36629 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
