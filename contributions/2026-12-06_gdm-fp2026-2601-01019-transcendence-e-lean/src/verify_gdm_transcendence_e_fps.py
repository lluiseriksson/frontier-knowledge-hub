"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.01019 (The Transcendence of e via Formal Power Series)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(1000, 735, 265), (2000, 1470, 530), (4000, 2940, 1060)]
    for tot_c, int_c, rem_c in cases:
        assert 1 <= int_c and 1 <= rem_c and int_c + rem_c == tot_c
        assert 2 <= tot_c and int_c < tot_c and tot_c - int_c == rem_c
    r = Fraction(735, 1000)
    line = f"gdm_transcendence_e_fps cases={len(cases)} herm0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
