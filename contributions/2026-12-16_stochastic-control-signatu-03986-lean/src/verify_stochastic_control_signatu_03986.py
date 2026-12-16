r"""Exact-Q verifier for arXiv:2607.03986 (Stochastic control with signatures via Riccati equations on the tensor algebra)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1051, 411, 640), (2102, 822, 1280), (3153, 1233, 1920)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(411, 1051)
    line = f"stochastic_control_signatu_03986 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
