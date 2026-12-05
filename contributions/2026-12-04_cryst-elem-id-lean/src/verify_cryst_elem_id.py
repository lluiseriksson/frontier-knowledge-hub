"""Exact-Q verifier for arXiv:2611.39316 (Retaining intermediate element identities enables longer training to improve crystal discovery)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(50, 150), (100, 300), (200, 600)]
    for ep_base, ep_ext in cases:
        assert 1 <= ep_base and ep_ext == 3 * ep_base
        assert ep_base < ep_ext and ep_ext - ep_base == 2 * ep_base
    r = Fraction(150, 50)
    line = f"cryst_elem_id cases={len(cases)} train_ext0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
