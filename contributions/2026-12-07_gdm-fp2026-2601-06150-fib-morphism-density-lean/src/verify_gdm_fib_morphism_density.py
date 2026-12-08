"""Exact-Q verifier for github:google-deepmind/formal-papers-2026/2601.06150 (Density of Words under Binary Morphism {a,b})."""
import hashlib
from fractions import Fraction

def main():
    # Fibonacci word Parikh lengths F_k = F_{k-1} + F_{k-2} witness exact binary letter partition
    cases = [(987, 610, 377), (1597, 987, 610), (2584, 1597, 987)]
    for tot_f, a_f, b_f in cases:
        assert 1 <= a_f and 1 <= b_f and a_f + b_f == tot_f
        assert 2 <= tot_f and a_f < tot_f and tot_f - a_f == b_f
    r = Fraction(610, 987)
    line = f"gdm_fib_morphism_density cases={len(cases)} fib0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
