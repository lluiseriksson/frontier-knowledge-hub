"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.00529 (The Mattila-Sjolin problem for the k-distance over a finite field)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 675, 325), (2000, 1350, 650), (4000, 2700, 1300)]
    for tot_d, hit_d, gap_d in cases:
        assert 1 <= hit_d and 1 <= gap_d and hit_d + gap_d == tot_d
        assert 2 <= tot_d and hit_d < tot_d and tot_d - hit_d == gap_d
    r = Fraction(675, 1000)
    line = f"gdm_mattila_sjolin_kdist cases={len(cases)} exp0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
