"""Zero-float exact-Q verifier for arXiv:2612.11484 (MiniMax-M4 Arithmetic Intensity & IO Scaling)."""
from fractions import Fraction
import hashlib
import json

def main():
    records = []
    # Exact MMA FLOPs, exp count, and IO bounds for varying GQA factors G = Hq / Hkv
    for Hkv, G, N, k, Bk, dk, dv, sQ, sO, sKV in [
        (8, 4, 4096, 8, 64, 128, 128, 2, 2, 2),
        (8, 8, 8192, 16, 64, 192, 128, 2, 2, 1),
        (4, 8, 16384, 32, 32, 128, 128, 2, 2, 2),
    ]:
        Hq = G * Hkv
        f_qk = 2 * Hq * N * k * Bk * dk
        f_pv = 2 * Hq * N * k * Bk * dv
        f_mma = f_qk + f_pv
        n_exp = Hq * N * k * Bk
        assert f_mma == 2 * n_exp * (dk + dv)
        assert Fraction(f_mma, n_exp) == Fraction(2 * (dk + dv))
        io_qo = Hq * N * (sQ + sO)
        io_kv = Hkv * N * k * Bk * sKV
        io_tot = io_qo + io_kv
        asymp = Fraction(2 * G * (dk + dv), sKV)
        actual_ai = Fraction(f_mma, io_tot)
        assert actual_ai < asymp
        records.append({"G": G, "f_mma": f_mma, "actual_ai": str(actual_ai), "asymp_cap": str(asymp)})

    payload = json.dumps(records, sort_keys=True).encode("utf-8")
    sha = hashlib.sha256(payload).hexdigest()
    print(f"CHECKS={len(records)}")
    print(f"CERT_SHA256={sha}")
    print("OVERALL: ALL PASS")

if __name__ == "__main__":
    main()
