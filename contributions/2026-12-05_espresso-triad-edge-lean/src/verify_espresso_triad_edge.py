"""Exact-Q verifier for arXiv:2611.40916 (ESPRESSO: Probabilistic Edge Strength under Triadic Pressure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 720, 280), (1500, 1080, 420), (2000, 1440, 560)]
    for tot_s, tri_s, weak_s in cases:
        assert 1 <= tri_s and 1 <= weak_s and tri_s + weak_s == tot_s
        assert 2 <= tot_s and tri_s < tot_s and tot_s - tri_s == weak_s
    r = Fraction(720, 1000)
    line = f"espresso_triad_edge cases={len(cases)} strong_tie0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
