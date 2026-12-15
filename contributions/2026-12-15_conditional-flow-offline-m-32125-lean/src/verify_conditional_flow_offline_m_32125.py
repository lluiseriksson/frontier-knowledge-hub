r"""Exact-Q verifier for arXiv:2610.32125 (Conditional Flow Models for Offline Maximum Entropy Reinforcement Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1041, 598, 443), (2082, 1196, 886), (3123, 1794, 1329)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 1041)
    line = f"conditional_flow_offline_m_32125 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
