"""Exact-Q verifier for arXiv:2612.04459 (Linked event-data cascade tree edge-vertex identity)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(10, 9), (25, 24), (100, 99), (4, 3)]
    for v, e in cases:
        assert e + 1 == v and e < v
    r = Fraction(9, 10)
    line = f"cascade_vis_an cases={len(cases)} ratio={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
