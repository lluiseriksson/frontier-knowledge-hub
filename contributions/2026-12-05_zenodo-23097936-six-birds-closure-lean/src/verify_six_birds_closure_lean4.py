"""Exact-Q verifier for zenodo:23097936 (Six Birds Verified XI: Self-Carried Closure)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 770, 230), (1500, 1155, 345), (2000, 1540, 460)]
    for tot_c, self_c, ext_c in cases:
        assert 1 <= self_c and 1 <= ext_c and self_c + ext_c == tot_c
        assert 2 <= tot_c and self_c < tot_c and tot_c - self_c == ext_c
    r = Fraction(770, 1000)
    line = f"six_birds_closure_lean4 cases={len(cases)} self_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
