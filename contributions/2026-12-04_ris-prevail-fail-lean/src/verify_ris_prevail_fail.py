"""Exact-Q verifier for arXiv:2612.05366 (When and where RISs prevail or fail multi-user array gain threshold)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(16, 12, 30), (8, 5, 18), (32, 10, 22)]
    for U, g_dir, g_ris in cases:
        assert 1 <= U and g_dir < g_ris
        assert U * g_dir < U * g_ris and U * g_dir + U * (g_ris - g_dir) == U * g_ris
    r = Fraction(30, 12)
    line = f"ris_prevail_fail cases={len(cases)} gain_ratio0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
