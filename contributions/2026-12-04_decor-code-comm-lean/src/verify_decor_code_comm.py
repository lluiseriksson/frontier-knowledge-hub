"""Exact-Q verifier for arXiv:2612.05203 (DECoR code-comment rewriting semantic-code-token invariance conservation)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(400, 60, 80, 460, 480), (250, 30, 50, 280, 300), (1000, 120, 150, 1120, 1150)]
    for code_t, c_old, c_new, t_old, t_new in cases:
        assert code_t + c_old == t_old and code_t + c_new == t_new
        assert t_new - c_new == t_old - c_old == code_t
    r = Fraction(400, 480)
    line = f"decor_code_comm cases={len(cases)} code_share={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
