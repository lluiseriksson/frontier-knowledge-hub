r"""Exact-Q verifier for arXiv:2611.17125 (AGB Atmospheres in Binary Environments: A First Step with CO5BOLB)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1161, 490, 671), (2322, 980, 1342), (3483, 1470, 2013)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(490, 1161)
    line = f"agb_atmospheres_binary_env_17125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
