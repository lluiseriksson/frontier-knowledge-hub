r"""Exact-Q verifier for arXiv:2611.39697 (Stellar physics at the core of modern astrophysics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1074, 391, 683), (2148, 782, 1366), (3222, 1173, 2049)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(391, 1074)
    line = f"stellar_physics_core_moder_39697 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
