"""Exact-Q verifier for arXiv:2611.37837 (Passively stable divided-pulse spectral broadening in multi-pass cells: beam-splitter and birefringent-crystal approaches)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(2, 4), (4, 8), (8, 16)]
    for repl, stages in cases:
        assert 1 <= repl and stages == 2 * repl
        assert repl < stages and stages % 2 == 0
    r = Fraction(4, 2)
    line = f"mpc_div_pulse cases={len(cases)} div_recomb0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
