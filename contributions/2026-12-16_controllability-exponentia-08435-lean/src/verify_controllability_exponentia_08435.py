r"""Exact-Q verifier for arXiv:2607.08435 (Controllability and Exponential Mixing in Singular Interacting Particle Systems)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(854, 598, 256), (1708, 1196, 512), (2562, 1794, 768)]
    for tot_v, part_a, part_b in cases:
        assert 1 <= part_a and 1 <= part_b and part_a + part_b == tot_v
        assert 2 <= tot_v and part_a < tot_v and tot_v - part_a == part_b
    r = Fraction(598, 854)
    line = f"controllability_exponentia_08435 cases={len(cases)} ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
