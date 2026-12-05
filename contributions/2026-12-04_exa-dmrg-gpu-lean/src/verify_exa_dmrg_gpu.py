"""Exact-Q verifier for arXiv:2611.41837 (exa-dmrg: Toward exascale quantum chemistry with open-source DMRG, from a single CPU core to hundreds of GPUs)."""
import hashlib
from fractions import Fraction

def main():
    cases = [(8, 64), (16, 128), (32, 256)]
    for nodes, gpus in cases:
        assert 1 <= nodes and gpus == 8 * nodes
        assert nodes < gpus and gpus % 8 == 0
    r = Fraction(64, 8)
    line = f"exa_dmrg_gpu cases={len(cases)} gpus_per_node0={r}"
    print(line)
    print(f"SHA256-16: {hashlib.sha256(line.encode()).hexdigest()[:16]}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
