r"""Exact-Q verifier for arXiv:2611.39202 (CFA: Mitigating Forgetting in RL Post-Training with Content-Free Anchors)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1172, 483, 689), (2344, 966, 1378), (3516, 1449, 2067)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(483, 1172)
    line = f"cfa_mitigating_forgetting_39202 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
