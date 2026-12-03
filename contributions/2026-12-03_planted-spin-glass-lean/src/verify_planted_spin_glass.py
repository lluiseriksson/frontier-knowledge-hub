"""Exact-Q audit for arXiv:2612.04236 (Valerian Demaurex, Chesson Sipling, Massimiliano Di Ventra):
Fully connected planted Ising spin glasses: Z_2 spin-flip invariance,
Mattis/planted ground-state global optimality, and exhaustive N=4 spin audit."""
import hashlib

def ising_energy(s, J):
    n = len(s)
    total = 0
    for i in range(n):
        for j in range(i + 1, n):
            total -= J[i][j] * s[i] * s[j]
    return total

def main():
    checks = []
    # 4-spin planted ground state t = (1, -1, 1, 1), J_ij = t_i * t_j
    t = (1, -1, 1, 1)
    n = 4
    J = [[t[i] * t[j] if i != j else 0 for j in range(n)] for i in range(n)]
    e_gs = ising_energy(t, J)
    assert e_gs == -6  # -(4*3/2) = -6
    # Exhaustive check over all 2^4 = 16 spin configurations
    gs_configs = []
    for mask in range(16):
        s = tuple(1 if (mask >> k) & 1 else -1 for k in range(n))
        neg_s = tuple(-x for x in s)
        es = ising_energy(s, J)
        assert es == ising_energy(neg_s, J)  # exact Z_2 symmetry
        overlap = sum(t[k] * s[k] for k in range(n))
        assert 2 * es == n - overlap * overlap  # exact planted identity
        assert es >= e_gs
        if es == e_gs:
            gs_configs.append(s)
    assert len(gs_configs) == 2 and t in gs_configs and tuple(-x for x in t) in gs_configs
    checks.append(f"N4_gs_E={e_gs},gs_deg={len(gs_configs)},all16_ok=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("PLANTED_SPIN_GLASS:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
