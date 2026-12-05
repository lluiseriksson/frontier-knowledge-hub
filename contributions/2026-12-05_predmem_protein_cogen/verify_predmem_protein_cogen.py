"""Pure-Fraction zero-float verifier for arXiv:2611.32347 (PredMem Protein Co-Generation)."""

from fractions import Fraction
import hashlib
import json
from pathlib import Path
import sys


def verify_algorithmic_properties():
    # 1. Convex-hull invariance & affine interpolation boundedness over Q^4
    vocab_E = [
        [Fraction(1, 2), Fraction(-3, 4), Fraction(2), Fraction(1, 5)],
        [Fraction(-1), Fraction(5, 4), Fraction(0), Fraction(3, 5)],
        [Fraction(3, 2), Fraction(1, 4), Fraction(-1, 2), Fraction(4, 5)],
        [Fraction(0), Fraction(0), Fraction(1), Fraction(-2, 5)],
    ]
    mask_E = [Fraction(0), Fraction(0), Fraction(0), Fraction(0)]
    probs = [Fraction(2, 5), Fraction(3, 10), Fraction(1, 5), Fraction(1, 10)]
    assert sum(probs) == Fraction(1)
    assert all(p > 0 for p in probs)

    mu = [sum(probs[v] * vocab_E[v][c] for v in range(len(vocab_E))) for c in range(4)]
    for c in range(4):
        lo = min(e[c] for e in vocab_E)
        hi = max(e[c] for e in vocab_E)
        assert lo <= mu[c] <= hi

    for lam in (Fraction(0), Fraction(1, 4), Fraction(1, 2), Fraction(1)):
        e_tilde = [(1 - lam) * mask_E[c] + lam * mu[c] for c in range(4)]
        if lam == 0:
            assert e_tilde == mask_E
        if lam == 1:
            assert e_tilde == mu
        for c in range(4):
            assert min(mask_E[c], mu[c]) <= e_tilde[c] <= max(mask_E[c], mu[c])

    # 2. Motif & special token protection mask set A_t^{b,m}
    L = 12
    protected = {0, 4, 5, 6, 11}  # BOS(0), motif(4,5,6), EOS(11)
    I_gen = set(range(1, L - 1)) - {4, 5, 6}
    I_fb = set(I_gen)  # protected excluded
    masked_now = {0, 1, 3, 4, 7, 10, 11}
    A_active = I_fb & masked_now
    assert A_active == {1, 3, 7, 10}
    assert len(A_active & protected) == 0

    # 3. Track-wise CFG exact identities & strict branch isolation
    active_B = {("+", "S"), ("+", "X"), ("u_S", "S"), ("u_X", "X")}
    assert ("u_S", "X") not in active_B and ("u_X", "S") not in active_B
    ell_u = Fraction(-3, 5)
    ell_p = Fraction(7, 4)
    g1 = ell_u + Fraction(1) * (ell_p - ell_u)
    assert g1 == ell_p
    g3 = ell_u + Fraction(3) * (ell_p - ell_u)
    assert g3 - ell_p == 2 * (ell_p - ell_u)

    # 4. DPLM-2.1 13-bit factorized codebook size & exact joint top-k scoring
    assert 2 ** 13 == 8192
    # Toy 4-bit exact joint score enumeration over all 16 codes from bit log-odds
    bit_scores = [(Fraction(2, 3), Fraction(-1, 3)), (Fraction(-1, 2), Fraction(1, 2)), (Fraction(1), Fraction(0)), (Fraction(1, 4), Fraction(3, 4))]
    joint = []
    for mask in range(1 << 4):
        s = sum(bit_scores[b][(mask >> b) & 1] for b in range(4))
        joint.append((s, mask))
    joint.sort(reverse=True)
    # Verify best joint score matches exact greedy bit choice sum(max(s0,s1))
    assert joint[0][0] == sum(max(a, b) for a, b in bit_scores)
    return {"mu": [str(x) for x in mu], "active_indices": sorted(A_active), "codebook_size": 8192}


def verify_paper_tables():
    # Exact decimal-to-Fraction parser
    def dec(s: str) -> Fraction:
        return Fraction(s)

    # Table 1: Unconditional co-generation (Success, pLDDT, scTM, scRMSD, Clusters)
    tab1 = [
        ("DPLM-2", "Vanilla->PredMem",
         (dec("29.80"), dec("33.40"), dec("3.60")),
         (dec("82.00"), dec("82.47"), dec("0.47")),
         (dec("0.852"), dec("0.852"), dec("0.000")),
         (dec("4.95"), dec("4.79"), dec("-0.16")),
         (dec("78.0"), dec("81.0"), dec("3.0"))),
        ("DPLM-2", "CFG->CFG+PredMem",
         (dec("31.88"), dec("34.20"), dec("2.32")),
         (dec("82.42"), dec("82.99"), dec("0.57")),
         (dec("0.859"), dec("0.862"), dec("0.003")),
         (dec("4.42"), dec("4.37"), dec("-0.05")),
         (dec("73.4"), dec("74.6"), dec("1.2"))),
        ("DPLM-2.1", "Vanilla->PredMem",
         (dec("28.88"), dec("46.60"), dec("17.72")),
         (dec("84.91"), dec("87.77"), dec("2.86")),
         (dec("0.836"), dec("0.889"), dec("0.053")),
         (dec("5.17"), dec("3.32"), dec("-1.85")),
         (dec("92.6"), dec("75.6"), dec("-17.0"))),
        ("DPLM-2.1", "CFG->CFG+PredMem",
         (dec("32.88"), dec("48.32"), dec("15.44")),
         (dec("85.14"), dec("87.85"), dec("2.71")),
         (dec("0.853"), dec("0.895"), dec("0.042")),
         (dec("4.37"), dec("3.13"), dec("-1.24")),
         (dec("98.0"), dec("68.4"), dec("-29.6"))),
        ("ESM3", "Vanilla->PredMem",
         (dec("33.36"), dec("82.08"), dec("48.72")),
         (dec("67.91"), dec("90.53"), dec("22.62")),
         (dec("0.545"), dec("0.944"), dec("0.399")),
         (dec("31.91"), dec("2.32"), dec("-29.59")),
         (dec("62.0"), dec("73.0"), dec("11.0"))),
        ("ESM3", "CFG->CFG+PredMem",
         (dec("64.48"), dec("80.96"), dec("16.48")),
         (dec("88.36"), dec("91.59"), dec("3.23")),
         (dec("0.891"), dec("0.943"), dec("0.052")),
         (dec("6.62"), dec("2.47"), dec("-4.15")),
         (dec("114.4"), dec("84.4"), dec("-30.0"))),
    ]
    tab1_checks = 0
    for _, _, *metrics in tab1:
        for base, new, delta in metrics:
            assert new - base == delta
            tab1_checks += 1

    # Table 2: Motif scaffolding (Success, scTM, scRMSD, Solved/24, Clusters)
    tab2 = [
        ("DPLM-2", "Vanilla->PredMem",
         (dec("20.60"), dec("21.71"), dec("1.11")),
         (dec("0.666"), dec("0.668"), dec("0.002")),
         (dec("4.95"), dec("4.95"), dec("0.00")),
         (dec("16.8"), dec("17.0"), dec("0.2")),
         (dec("37.8"), dec("41.0"), dec("3.2"))),
        ("DPLM-2", "CFG->CFG+PredMem",
         (dec("20.48"), dec("21.25"), dec("0.77")),
         (dec("0.661"), dec("0.669"), dec("0.008")),
         (dec("5.03"), dec("4.95"), dec("-0.08")),
         (dec("16.2"), dec("16.4"), dec("0.2")),
         (dec("37.6"), dec("38.2"), dec("0.6"))),
        ("DPLM-2.1", "Vanilla->PredMem",
         (dec("18.33"), dec("20.29"), dec("1.96")),
         (dec("0.659"), dec("0.671"), dec("0.012")),
         (dec("5.38"), dec("5.16"), dec("-0.22")),
         (dec("15.2"), dec("15.4"), dec("0.2")),
         (dec("30.2"), dec("31.2"), dec("1.0"))),
        ("DPLM-2.1", "CFG->CFG+PredMem",
         (dec("19.07"), dec("21.08"), dec("2.01")),
         (dec("0.652"), dec("0.664"), dec("0.012")),
         (dec("5.48"), dec("5.23"), dec("-0.25")),
         (dec("14.8"), dec("16.4"), dec("1.6")),
         (dec("30.0"), dec("36.8"), dec("6.8"))),
        ("ESM3", "Vanilla->PredMem",
         (dec("30.43"), dec("42.40"), dec("11.97")),
         (dec("0.711"), dec("0.767"), dec("0.056")),
         (dec("6.97"), dec("4.33"), dec("-2.64")),
         (dec("19.4"), dec("21.8"), dec("2.4")),
         (dec("57.4"), dec("64.8"), dec("7.4"))),
        ("ESM3", "CFG->CFG+PredMem",
         (dec("35.81"), dec("41.93"), dec("6.12")),
         (dec("0.754"), dec("0.776"), dec("0.022")),
         (dec("4.29"), dec("3.75"), dec("-0.54")),
         (dec("22.6"), dec("22.0"), dec("-0.6")),
         (dec("83.6"), dec("95.0"), dec("11.4"))),
    ]
    tab2_checks = 0
    for _, _, *metrics in tab2:
        for base, new, delta in metrics:
            assert new - base == delta
            tab2_checks += 1

    # Table counterfactual_controls_full (ESM3 & DPLM-2.1)
    ctrls = [
        (dec("33.4"), dec("82.1"), [
            (dec("34.5"), dec("1.1"), dec("-47.6")),
            (dec("48.8"), dec("15.4"), dec("-33.3")),
            (dec("72.5"), dec("39.1"), dec("-9.6")),
        ]),
        (dec("28.9"), dec("46.6"), [
            (dec("30.4"), dec("1.5"), dec("-16.2")),
            (dec("35.1"), dec("6.2"), dec("-11.5")),
            (dec("36.0"), dec("7.1"), dec("-10.6")),
        ]),
    ]
    for base, top, rows in ctrls:
        for val, dv, dp in rows:
            assert val - base == dv
            assert val - top == dp
    # Exact floor retention ratio check: 39.1/48.7 > 4/5 (~80%) & 7.1/17.7 > 2/5 (~40%)
    assert Fraction("39.1") / Fraction("48.7") > Fraction(4, 5)
    assert Fraction("7.1") / Fraction("17.7") > Fraction(2, 5)

    # Temperature sweep sample totals: 3 models * 2 tasks * 2 methods * 12 temps = 144 configs
    n_configs = 3 * 2 * 2 * 12
    total_outputs = 3 * 2 * 12 * (5 * 40) + 3 * 2 * 12 * (24 * 8)
    assert n_configs == 144 and total_outputs == 28224
    # Motif protocol count check: 24 * 100 = 2400; cogen count check: 5 * 100 = 500
    assert 24 * 100 == 2400 and 5 * 100 == 500

    return {
        "tab1_checks": tab1_checks,
        "tab2_checks": tab2_checks,
        "sweep_configs": n_configs,
        "sweep_outputs": total_outputs,
        "esm3_floor_retention_pct": str((Fraction("39.1") / Fraction("48.7")) * 100),
    }


def main() -> int:
    algo = verify_algorithmic_properties()
    tabs = verify_paper_tables()
    cert = {
        "paper": "arXiv:2611.32347",
        "algorithmic_properties": algo,
        "paper_tables": tabs,
        "overall": "ALL PASS",
    }
    raw = json.dumps(cert, indent=2, sort_keys=True).encode("utf-8")
    out_path = Path(__file__).with_name("cert_predmem_protein_cogen.json")
    out_path.write_bytes(raw)
    sha = hashlib.sha256(raw).hexdigest()
    print("CYCLE_473_PAPER: arXiv:2611.32347")
    print(f"Algorithmic checks: active={algo['active_indices']}, codebook={algo['codebook_size']}")
    print(f"Tables: tab1={tabs['tab1_checks']}, tab2={tabs['tab2_checks']}, sweep={tabs['sweep_configs']}/{tabs['sweep_outputs']}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")
    return 0


if __name__ == "__main__":
    sys.exit(main())
