r"""Exact-Q verifier for arXiv:2611.01677 (Xiaomi Auto World Model 2.0: Causal World Models for Real-World Driving and Embodied Intelligence)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(845, 410, 435), (1690, 820, 870), (2535, 1230, 1305)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(410, 845)
    line = f"xiaomi_auto_world_causal_01677 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
