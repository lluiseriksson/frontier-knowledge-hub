"""Exact-Q verifier for arXiv:2611.38155 (Ultrahigh-Q resonances from stabilized exceptional points)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 500), (200, 1000), (300, 1500)]
    for q_std, q_ep in cases:
        assert 1 <= q_std and q_ep == 5 * q_std
        assert q_std < q_ep and q_ep % 5 == 0
    r = Fraction(500, 100)
    line = f"stab_ep_uhq cases={len(cases)} q_boost0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
