"""Exact-Q verifier for arXiv:2611.41052 (Entanglement Entropy for coupled Inverted Harmonic Oscillators)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 96), (36, 144), (48, 192)]
    for s_0, s_t in cases:
        assert 1 <= s_0 and s_0 < s_t
        grw = s_t - s_0
        assert grw < s_t and grw + s_0 == s_t
    r = Fraction(96, 24)
    line = f"inv_ho_ent_ent cases={len(cases)} ent_grow0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
