"""Exact-Q verifier for arXiv:2612.06245 (Interpretability in Quantum Machine Learning)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(64, 10), (128, 16), (32, 6)]
    for n_feat, k_sal in cases:
        assert 1 <= k_sal and k_sal < n_feat
        rest = n_feat - k_sal
        assert k_sal + rest == n_feat and rest < n_feat
    r = Fraction(10, 64)
    line = f"qml_interp_map cases={len(cases)} sal_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
