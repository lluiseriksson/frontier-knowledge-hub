"""Exact-Q verifier for arXiv:2612.02227 (Genevra generative climate-extreme ensemble scaling)."""
import hashlib
from fractions import Fraction

def main():
    budget = 100000
    c_esm, c_emu = 1000, 1  # 1000x cheaper flow-matching emulator
    n_esm = budget // c_esm
    n_emu = budget // c_emu
    assert n_emu == 1000 * n_esm
    # Expected hits of a 1-in-1000yr extreme event
    assert Fraction(n_esm, 1000) == Fraction(1, 10)
    assert Fraction(n_emu, 1000) == Fraction(100, 1)
    line = f"n_esm={n_esm} n_emu={n_emu} hits_1000yr_emu={Fraction(n_emu, 1000)}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
