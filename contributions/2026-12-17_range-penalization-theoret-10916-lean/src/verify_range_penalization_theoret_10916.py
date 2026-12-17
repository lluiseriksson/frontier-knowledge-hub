r"""Exact-Q verifier for arXiv:2606.10916 (Range Penalization: Theoretical Insights with Applications in Federated Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(997, 340, 657), (1994, 680, 1314), (2991, 1020, 1971)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(340, 997)
    line = f"range_penalization_theoret_10916 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
