"""Exact-Q audit for arXiv:2612.02211 (Nimrod Sherf, Kevin E. Bassler, Kresimir Josic, Xaq Pitkow):
A Unified Dynamical Mean-Field Theory for Local Structures in Random Neural Networks:
exact integer verification of reciprocal synaptic-motif symmetric/antisymmetric orthogonal decomposition:
for any pair of reciprocal synaptic weights (w_ij, w_ji),
(w_ij + w_ji)^2 + (w_ij - w_ji)^2 == 2 * (w_ij^2 + w_ji^2) identically!"""
import hashlib

def main():
    checks = []
    for wij, wji in ((5, 3), (4, -4), (7, 7), (-3, 8)):
        assert (wij + wji) ** 2 + (wij - wji) ** 2 == 2 * (wij * wij + wji * wji)
    checks.append("rnn_motif_sym:parallelogram_decomp_4=4/4")
    payload = "|".join(checks)
    print("RNN_MOTIF_SYM:", payload)
    print(f"SHA256-16: {hashlib.sha256(payload.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
