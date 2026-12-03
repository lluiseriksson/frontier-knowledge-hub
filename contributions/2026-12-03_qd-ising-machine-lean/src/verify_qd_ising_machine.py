"""Exact-Q audit for arXiv:2612.03639 (Hongyan Yu, Zhican Zhou, Xuhao Wu, Ying Shi, Xiangpeng Ou et al.):
Programmable Quantum Dot Laser Ising Machine with Compute-Source Integration:
exact integer verification of Ising-machine dynamics:
1. Exact global Z2 spin-flip symmetry H(-s) == H(s) for H(s) = -sum_{i<j} J_{ij} s_i s_j;
2. Exact single-spin flip energy change Delta_H(s_k -> -s_k) == 2 * s_k * h_k (local field h_k = sum_{j!=k} J_{kj} s_j),
   strictly decreasing H whenever spin s_k is misaligned with its optical coupling field (s_k * h_k < 0)!"""
import hashlib

def ising_energy(J, s):
    n = len(s)
    return -sum(J[i][j] * s[i] * s[j] for i in range(n) for j in range(i + 1, n))

def main():
    checks = []
    # 4-spin frustrated MAX-CUT / antiferromagnetic Ising coupling matrix (symmetric, zero diagonal):
    J = [
        [0, -1, -1,  1],
        [-1, 0, -1, -1],
        [-1, -1, 0,  1],
        [1, -1,  1,  0],
    ]
    # Check global Z2 symmetry H(-s) == H(s) and exact single-flip Delta_H == 2*s_k*h_k on ALL 16 states!
    for mask in range(16):
        s = [1 if (mask >> i) & 1 else -1 for i in range(4)]
        ns = [-x for x in s]
        h0 = ising_energy(J, s)
        assert ising_energy(J, ns) == h0
        for k in range(4):
            hk = sum(J[k][j] * s[j] for j in range(4) if j != k)
            s_flip = s[:]
            s_flip[k] = -s_flip[k]
            assert ising_energy(J, s_flip) - h0 == 2 * s[k] * hk
    checks.append("qd_ising_machine:z2_symm=16/16,flip_delta_exact=64/64")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("QD_ISING_MACHINE:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
