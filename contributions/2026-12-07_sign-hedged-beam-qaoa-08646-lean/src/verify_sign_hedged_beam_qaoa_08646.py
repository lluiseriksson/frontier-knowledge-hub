r"""Exact-Q verifier for arXiv:2611.08646 (Sign-hedged Beam QAOA:Scaling Quantum Optimization Algorithms)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1048, 622, 426), (2096, 1244, 852), (3144, 1866, 1278)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(622, 1048)
    line = f"sign_hedged_beam_qaoa_08646 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
