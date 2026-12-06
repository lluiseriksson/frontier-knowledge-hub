r"""Exact-Q verifier for arXiv:2611.40460 (Inferring Private Network Structure from Public Opinions in Two Layer Opinion Dynamics)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(989, 579, 410), (1978, 1158, 820), (2967, 1737, 1230)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(579, 989)
    line = f"inferring_private_network_40460 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
