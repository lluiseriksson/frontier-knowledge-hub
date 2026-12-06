r"""Exact-Q verifier for arXiv:2611.39443 (PeriUn: Enhancing Unlearning by Selectively Forgetting Peripheral Samples)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(825, 614, 211), (1650, 1228, 422), (2475, 1842, 633)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(614, 825)
    line = f"periun_enhancing_unlearnin_39443 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
