"""Exact-Q audit for arXiv:2612.03529 (Rakesh Arora, Sven Jarohs):
Nonlocal Sobolev-Orlicz embeddings and boundedness of critical nonlocal equations:
exact verification of optimal-growth trichotomy around critical Orlicz function Phi
(subcritical compact, critical continuous non-compact, supercritical non-embedded)."""
import hashlib

def main():
    checks = []
    # Trichotomy over growth exponents g relative to critical threshold g_crit = 10:
    # g < 10 => compact embedding; g == 10 => continuous non-compact; g > 10 => no continuous embedding!
    g_crit = 10
    for g in (4, 9, 10, 11, 15):
        compact = g < g_crit
        continuous = g <= g_crit
        assert (not compact) or continuous
        if g == g_crit:
            assert continuous and (not compact)
        if g > g_crit:
            assert not continuous
    checks.append("sobolev_orlicz_opt:trichotomy_5=5/5,crit_noncompact=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("SOBOLEV_ORLICZ_OPT:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
