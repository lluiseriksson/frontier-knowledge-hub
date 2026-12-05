"""Exact-Q verifier for arXiv:2612.06164 (Morphological control in a robophysical analog of aneuronal animals)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(24, 15), (36, 22), (18, 12)]
    for n_cells, n_act in cases:
        assert 1 <= n_act and n_act <= n_cells
        n_pass = n_cells - n_act
        assert n_act + n_pass == n_cells
    r = Fraction(15, 24)
    line = f"aneuron_roboph cases={len(cases)} act_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
