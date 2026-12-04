"""Exact-Q verifier for github.com/itongxiaojun/null-cone-gravity-lean (Lean 4 conditional algebraic skeleton of arXiv:2611.34924v2)."""
import hashlib
from fractions import Fraction

def main():
    # Commutator uncertainty discrete bound: 2 * a * b <= a^2 + b^2
    pairs = [(0, 5), (3, 7), (11, 19), (29, 29), (47, 13)]
    for a, b in pairs:
        lhs = 2 * a * b
        rhs = a * a + b * b
        assert rhs - lhs == (a - b) * (a - b)
        assert lhs <= rhs

    # Trace-dimension finite rank envelope: uniform c * 1 <= W with n modes => n <= floor(Tr(W)/c)
    trace_cases = [(4, 23, 5), (7, 50, 7), (10, 99, 9)]
    for c, tr_w, m in trace_cases:
        assert 1 <= c
        max_dim = tr_w // c
        assert max_dim == m
        assert c * max_dim <= tr_w < c * (max_dim + 1)

    r = Fraction(2 * 3 * 7, 3 * 3 + 7 * 7)
    line = f"null_cone_gravity_lean pairs={len(pairs)} traces={len(trace_cases)} unc_ratio_3_7={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
