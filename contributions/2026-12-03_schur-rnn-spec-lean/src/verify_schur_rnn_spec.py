"""Exact-Q audit for arXiv:2612.02840 (Alexander Lanine, Liana Akobian, N Alex Cayco-Gajic):
Learning interpretable Schur forms of recurrent weight matrices:
exact integer verification of 2x2 upper-triangular Schur-form spectral invariance:
for W = [[a, b], [0, d]], BOTH trace tr(W) = a + d and determinant det(W) = a * d - b * 0 == a * d
are 100% invariant to arbitrary feedforward coupling strength b (cleanly separating spectrum from feedforward gain)!"""
import hashlib

def main():
    checks = []
    a, d = 3, -5
    for b in (-100, -1, 0, 7, 999):
        tr = a + d
        det = a * d - b * 0
        assert tr == -2 and det == -15
        # Characteristic polynomial p(lam) = lam^2 - tr*lam + det vanishes at lam = a and lam = d
        assert a * a - tr * a + det == 0
        assert d * d - tr * d + det == 0
    checks.append("schur_rnn_spec:feedforward_invariance_5=5/5")
    payload = "|".join(checks)
    print("SCHUR_RNN_SPEC:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
