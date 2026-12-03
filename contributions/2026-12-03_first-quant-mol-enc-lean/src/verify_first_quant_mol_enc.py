"""Exact-Q audit for arXiv:2612.01835 (Hamzat Adebayo Akande, Benjamin Lasorne, Bruno Senjean):
First Quantization Encoding Algorithms for Molecular Systems with Operator-Level Fermionic Constraints:
exact integer verification of First-vs-Second Quantization qubit-count crossover:
second quantization (Jordan-Wigner) requires M qubits for N electrons in M spin-orbitals,
while first quantization requires N * ceil(log2 M) qubits -> strictly fewer qubits whenever
N * log2(M) < M (e.g., M = 2^k basis orbitals: N * k < 2^k, exponential basis savings for large M >> N!)."""
import hashlib

def main():
    checks = []
    # Exact crossover at M = 2^k spin-orbitals for N electrons:
    # 1st quantization qubits Q_1 = N * k vs 2nd quantization Q_2 = 2^k:
    for N, k in ((4, 6), (8, 7), (10, 8), (16, 9), (32, 10)):
        Q1 = N * k
        Q2 = 1 << k
        assert Q1 < Q2
    # Reverse regime (minimal basis M ~ N): e.g. N=6, M=8 (k=3) -> Q1=18 > Q2=8 (2nd quant wins!):
    assert 6 * 3 > (1 << 3)
    checks.append("first_quant_mol_enc:large_basis_savings=5/5,minimal_basis_flip=True")

    payload = "|".join(checks)
    digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()[:16]
    print("FIRST_QUANT_MOL_ENC:", payload)
    print(f"SHA256-16: {digest}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
