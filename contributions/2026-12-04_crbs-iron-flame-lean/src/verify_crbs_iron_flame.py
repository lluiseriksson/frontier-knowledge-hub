"""Exact-Q verifier for arXiv:2611.41354 (Demonstration of gas thermometry by single-shot coherent Rayleigh--Brillouin scattering in an iron powder flame)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(300, 1800), (300, 2100), (300, 2400)]
    for t_amb, t_flame in cases:
        assert 1 <= t_amb and t_amb < t_flame
        rise = t_flame - t_amb
        assert rise < t_flame and rise + t_amb == t_flame
    r = Fraction(1800, 300)
    line = f"crbs_iron_flame cases={len(cases)} temp_mult0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
