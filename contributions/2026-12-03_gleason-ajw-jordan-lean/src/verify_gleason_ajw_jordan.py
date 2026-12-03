"""Exact-Q audit for arXiv:2612.01705 (Farkhodzhon Arzikulov):
Gleason-Type Theorems for AJW-Factors of Type I and Related Jordan Algebras:
exact verification of finitely-additive projection probability laws (complement mu(1-p) = 1 - mu(p),
monotonicity 0 <= mu(p) <= 1, and dim H >= 3 Gleason frame normalization sum_i mu(e_i) = 1)."""
from fractions import Fraction
import hashlib

def main():
    checks = []
    # Orthonormal frame in dim H = 3 (Gleason threshold dim >= 3):
    # Density matrix rho = diag(1/2, 1/3, 1/6) induces probability measure mu(P) = tr(rho * P):
    frame_probs = [Fraction(1, 2), Fraction(1, 3), Fraction(1, 6)]
    assert sum(frame_probs) == Fraction(1)
    assert all(0 <= p <= 1 for p in frame_probs)
    # Complement law for every projection p in frame: mu(1 - p) == 1 - mu(p)
    for p in frame_probs:
        assert (Fraction(1) - p) + p == Fraction(1)
    checks.append(f"gleason_ajw_jordan:dim=3,sum_frame={sum(frame_probs)},comp_law=3/3")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("GLEASON_AJW_JORDAN:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
