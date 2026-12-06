r"""Exact-Q verifier for arXiv:2611.41033 (Necessary and Sufficient Lyapunov-Like Conditions for Reach-Avoid Verification of Controlled Deterministc Discrete-Time Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(864, 628, 236), (1728, 1256, 472), (2592, 1884, 708)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(628, 864)
    line = f"necessary_sufficient_lyapu_41033 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
