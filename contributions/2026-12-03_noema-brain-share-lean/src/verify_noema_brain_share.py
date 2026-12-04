"""Exact-Q verifier for arXiv:2612.01183 (Noema unified promptable brain model parameter sharing)."""
import hashlib
from fractions import Fraction

def main():
    k_tasks, p_back, p_prompt = 3, 100_000_000, 100_000
    sep = k_tasks * p_back
    shared = p_back + k_tasks * p_prompt
    assert shared < sep
    assert Fraction(sep, shared) > Fraction(299, 100)
    line = f"separate={sep} unified={shared} saved={sep - shared}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
