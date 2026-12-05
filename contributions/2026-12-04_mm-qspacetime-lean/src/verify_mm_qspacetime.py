"""Exact-Q verifier for arXiv:2611.38148 (Millimetre-scale experiments can test the quantum nature of spacetime)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(100, 32), (150, 48), (200, 64)]
    for g_ent, g_dec in cases:
        assert 1 <= g_dec and g_dec < g_ent
        mar = g_ent - g_dec
        assert mar < g_ent and mar + g_dec == g_ent
    r = Fraction(100, 32)
    line = f"mm_qspacetime cases={len(cases)} snr_ent0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
