"""Exact-Q audit for arXiv:2612.01042 (Hong Qiu, Jiaxue Fu):
Long-term dynamics of a class of stochastic two-strain epidemic models with two-stage vaccination:
exact verification that Qiu-Fu's 3-regime classification over nonzero threshold sign triples
(sgn(lam1), sgn(lam_phi), sgn(lam_{1|phi})) in {+1, -1}^3 partitions all 8 sign octants exhaustively and disjointly."""
import hashlib

def classify(s1, sp, s1p):
    # Both persist: (s1 > 0 and sp > 0 and s1p > 0) or (s1 > 0 and sp < 0)
    # Strain 1 extinct, Strain 2 persists: (s1 > 0 and sp > 0 and s1p < 0) or (s1 < 0 and sp > 0)
    # Both extinct: (s1 < 0 and sp < 0)
    r_both = (s1 > 0 and sp > 0 and s1p > 0) or (s1 > 0 and sp < 0)
    r_s2   = (s1 > 0 and sp > 0 and s1p < 0) or (s1 < 0 and sp > 0)
    r_ext  = (s1 < 0 and sp < 0)
    hits = int(r_both) + int(r_s2) + int(r_ext)
    assert hits == 1
    return "both" if r_both else ("s2_only" if r_s2 else "extinct")

def main():
    checks = []
    counts = {"both": 0, "s2_only": 0, "extinct": 0}
    for s1 in (-1, 1):
        for sp in (-1, 1):
            for s1p in (-1, 1):
                counts[classify(s1, sp, s1p)] += 1
    assert sum(counts.values()) == 8
    assert counts == {"both": 3, "s2_only": 3, "extinct": 2}
    checks.append(f"two_strain_vacc_trich:octants=8/8,both=3,s2=3,ext=2")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("TWO_STRAIN_VACC_TRICH:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
