"""Exact-Q verifier for arXiv:2612.10759 (Ballistic Lattice Hamiltonian & NP Couplings)."""
from fractions import Fraction
import hashlib
import json

PAPER = "arXiv:2612.10759"
TITLE = "Ballistic energy transport in lattice model with NP symmetric cubic and quartic nonlinearities"


def check_quadratic_hamiltonian_invariances() -> dict:
    # Eq. (eq:one-dimensionallattice): H = 1/2 sum p_n^2 + 1/2 sum (q_{n+1} - q_n)^2
    p = [Fraction(1, 2), Fraction(-3, 4), Fraction(2, 5)]
    q = [Fraction(1, 3), Fraction(5, 6), Fraction(-1, 2)]
    ham = Fraction(1, 2) * sum(pi * pi for pi in p) + Fraction(1, 2) * sum(
        (q[(i + 1) % 3] - q[i]) ** 2 for i in range(3)
    )
    assert ham >= 0
    # Zero-momentum / uniform-displacement translation invariance q_n -> q_n + c
    c = Fraction(11, 7)
    q_tr = [qi + c for qi in q]
    ham_tr = Fraction(1, 2) * sum(pi * pi for pi in p) + Fraction(1, 2) * sum(
        (q_tr[(i + 1) % 3] - q_tr[i]) ** 2 for i in range(3)
    )
    # Parity inversion (q, p) -> (-q, -p)
    ham_par = Fraction(1, 2) * sum((-pi) ** 2 for pi in p) + Fraction(1, 2) * sum(
        (-q[(i + 1) % 3] - (-q[i])) ** 2 for i in range(3)
    )
    assert ham == ham_tr == ham_par
    return {"name": "quadratic_hamiltonian_invariances", "ham": str(ham), "pass": True}


def check_odd_mode_selector_coefficient() -> dict:
    # Eq. (eq:ar): (1 - (-1)^r) / 2 vanishes for even r and equals 1 for odd r
    signs = [((1 - ((-1) ** r)) // 2) for r in range(1, 9)]
    assert signs == [1, 0, 1, 0, 1, 0, 1, 0]
    # NP symmetric quartic term: parity (q -> -q) leaves [q_{n+r} - (-1)^r q_n]^4 unchanged!
    q_a, q_b = Fraction(2, 3), Fraction(-5, 4)
    for r in [1, 2, 3, 4]:
        d_pos = (q_a - ((-1) ** r) * q_b) ** 4
        d_neg = (-q_a - ((-1) ** r) * (-q_b)) ** 4
        assert d_pos == d_neg >= 0
    return {"name": "odd_mode_selector_coefficient", "signs": signs, "pass": True}


def check_np_symmetric_cubic_parity_sign_flip() -> dict:
    # Odd cubic force symmetry under q -> -q flips cubic potential sum while preserving quartic & quadratic terms
    q_a, q_b = Fraction(3, 5), Fraction(1, 4)
    r = 1  # odd mode: (-1)^r = -1 -> difference becomes q_a + q_b
    cubic_pos = (q_a - ((-1) ** r) * q_b) ** 3
    cubic_neg = (-q_a - ((-1) ** r) * (-q_b)) ** 3
    assert cubic_pos == (q_a + q_b) ** 3
    assert cubic_neg == -cubic_pos
    return {"name": "np_symmetric_cubic_parity_sign_flip", "cubic_pos": str(cubic_pos), "pass": True}


def main() -> None:
    checks = [
        check_quadratic_hamiltonian_invariances(),
        check_odd_mode_selector_coefficient(),
        check_np_symmetric_cubic_parity_sign_flip(),
    ]
    payload = {"paper": PAPER, "title": TITLE, "checks": checks}
    cert_sha256 = hashlib.sha256(json.dumps(payload, sort_keys=True).encode("utf-8")).hexdigest()
    print(f"CHECKS={len(checks)}")
    print(f"CERT_SHA256={cert_sha256}")
    print("OVERALL: ALL PASS")


if __name__ == "__main__":
    main()
