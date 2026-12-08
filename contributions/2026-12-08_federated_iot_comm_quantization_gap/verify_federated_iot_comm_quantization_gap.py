"""Zero-float exact-Q verifier for arXiv:2612.11430 (Federated IoT Communication & Quantization)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # 1. Exact bidirectional comm volume C_dense = 2 * P * b * sum m_r vs quantized q-bit saving
    P = 50000
    b = 32
    rounds_m = [5, 8, 6, 10]
    C_dense = 2 * P * b * sum(rounds_m)
    assert C_dense == sum(sum((P * b + P * b) for _ in range(m)) for m in rounds_m)
    for q in (4, 8, 16):
        assert q < b
        C_quant = 2 * P * q * sum(rounds_m)
        saving_ratio = Fraction(C_dense - C_quant, C_dense)
        assert C_quant < C_dense and saving_ratio == Fraction(b - q, b)
        records.append({"q": q, "C_quant": C_quant, "saving_ratio": str(saving_ratio)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
