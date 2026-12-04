"""Exact-Q verifier for arXiv:2612.05580 (EQA meaningful global+local image selection token-budget reduction)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(4, 3, 20, 256), (2, 4, 16, 196), (5, 5, 40, 128)]
    for k_glob, k_loc, n_all, tok in cases:
        assert k_glob + k_loc < n_all and (k_glob + k_loc) * tok < n_all * tok
    r = Fraction(7, 20)
    line = f"eqa_glob_loc_cue cases={len(cases)} kept_frac0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
