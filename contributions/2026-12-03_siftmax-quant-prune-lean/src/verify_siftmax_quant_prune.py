#!/usr/bin/env python3
"""Exact-Q verifier for arXiv:2612.00706 (SiftMax progressive quantized MaxSim pruning)."""
import hashlib
from fractions import Fraction

def main() -> None:
    eps = Fraction(1, 20)
    tau = Fraction(17, 10)
    # Candidate quantized scores per query token (2 query tokens, 3 doc tokens)
    q_hat = [
        [Fraction(7, 10), Fraction(15, 20), Fraction(6, 10)],
        [Fraction(4, 5), Fraction(13, 20), Fraction(7, 10)],
    ]
    maxsim_hat = sum(max(row) for row in q_hat)
    ub = maxsim_hat + len(q_hat) * eps
    assert maxsim_hat == Fraction(31, 20)
    assert ub == Fraction(33, 20) < tau
    # Worst-case true scores (+eps everywhere) still strictly < tau
    worst_true = sum(max(x + eps for x in row) for row in q_hat)
    assert worst_true == ub < tau
    lines = [f"maxsim_hat={maxsim_hat} ub={ub} tau={tau} safe_prune={ub < tau}"]
    digest = hashlib.sha256("\n".join(lines).encode()).hexdigest()[:16]
    print("\n".join(lines))
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
